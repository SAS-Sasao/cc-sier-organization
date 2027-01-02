#!/usr/bin/env python3
"""ERP ドキュメント群の図を生成し、各 MD のマーカー間へ差し込む。

手で SVG を複製しないための生成器。図は erp_figs*.py にあり、ここは載せる頁を決めて差し込むだけ。立ち位置図は全部の文書に載せ、
**開いているページだけを現在地として強調する**ため、同じ図の変種が複数要る。
複製すると必ずどれかが古くなるので、ここで一元生成する。

使い方: python3 tools/visual/gen-erp-diagrams.py
マーカー: <!-- diagram:{id} --> ... <!-- /diagram:{id} -->
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from erp_docmap import doc_map  # noqa: E402
import erp_figs_intro_a as IA  # noqa: E402
import erp_figs_intro_b as IB  # noqa: E402
import erp_figs_arch_a as ARCH_A  # noqa: E402
import erp_figs_arch_b as ARCH_B  # noqa: E402
import erp_figs_arch_c as ARCH_C  # noqa: E402
import erp_figs_arch_d as ARCH_D  # noqa: E402
import erp_figs_impl_a as IMPL_A  # noqa: E402
import erp_figs_impl_b as IMPL_B  # noqa: E402
import erp_figs_impl_c as IMPL_C  # noqa: E402
import erp_figs_impl_d as IMPL_D  # noqa: E402
import erp_figs_ops_a as OPS_A  # noqa: E402
import erp_figs_ops_b as OPS_B  # noqa: E402
from erp_figs import (architecture_v2, business_v2, handoff_v2, maturity_v2,  # noqa: E402
                      seisan_cycles_v2, seisan_flow_all)
from erp_figs_now import future_loops, glue_future, now_loops  # noqa: E402
import erp_figs_tenant as TENANT  # noqa: E402
from erp_figs_overview import overview_tate, overview_yoko  # noqa: E402
from erp_parts import switch  # noqa: E402

ERP = Path("docs/erp")


def inject(path: Path, did: str, svg: str) -> bool:
    s = path.read_text(encoding="utf-8")
    open_m, close_m = f"<!-- diagram:{did} -->", f"<!-- /diagram:{did} -->"
    block = f"{open_m}\n\n{svg}\n\n{close_m}"
    if open_m in s and close_m in s:
        new = re.sub(re.escape(open_m) + r".*?" + re.escape(close_m), lambda _: block, s, flags=re.S)
    else:
        return False
    if new == s:
        return False
    path.write_text(new, encoding="utf-8")
    return True


if __name__ == "__main__":
    a20 = switch(("横に並べる", overview_yoko()), ("縦に並べる", overview_tate()))      # 頁のボタンで切り替える
    targets = {
        # A-01 は 2 箇所に載せる（運営ガイド §1.2 とアーキ 00 §1.2）。A-20 は 3 箇所（アーキ 00 §1.1・運営ガイド §1.1・事前整理の計画 §2.2）。
        # 詳細（A-02 / A-03）はアーキテクチャ側だけ。
        "pj-operation-guide": [("h-02", OPS_A.org_chart_v2()),
                               ("o-07", OPS_A.dev_loop_v2()),
                               ("a-01", architecture_v2()),
                               ("a-20", a20)],
        "architecture/00-overview": [("a-20", a20),
                                     ("a-01", architecture_v2())],
        "architecture/01-business": [("y-06", business_v2()),
                                     ("y-08", ARCH_A.target_map_v2()),
                                     ("y-05", handoff_v2()),
                                     ("y-01", ARCH_A.revenue_path_v2())],
        # 2026-12-31 に 01 を分けた: DX レベルの判定（Y-07）は 17
        "architecture/17-dx-level": [("y-07", ARCH_A.dx_level_map_v2())],
        "architecture/18-tenant-isolation": [("a-39", TENANT.tenant_path()), ("e-03", TENANT.tenant_models())],
        "architecture/03-infrastructure": [("e-01", ARCH_A.system_landscape_v2())],
        # 2026-12-31 に 03 を分けた: Aurora と Glue への反映（A-13・A-14）は 16
        "architecture/16-aurora-glue": [("a-13", ARCH_A.catalog_entry()),
                                        ("a-14", ARCH_A.schema_release())],
        # 2026-12-31 に 04 を分けた: エンティティの一覧（A-15）は 14、取引（A-18・A-22）は 15。旧 08 の A-20 は 00
        "architecture/04-data": [("a-04", ARCH_B.data_matrix_v2()),
                                 ("a-05", ARCH_B.golden_pattern_v2()),
                                 ("a-06", ARCH_B.master_decision_v2())],
        "architecture/14-entity-list": [("a-15", ARCH_B.manage_place())],
        "architecture/15-transaction-items": [("a-18", ARCH_B.latency_map()),
                                              ("a-22", ARCH_B.transaction_model())],
        # 2026-12-31 に 05 を分けた: サービス HUB の作り方（A-16・A-17・A-21）は 12、意味の管理（A-07〜A-09）は 13
        "architecture/05-data-future": [("a-23", ARCH_C.two_hubs())],
        "architecture/12-service-hub": [("a-16", ARCH_C.hub_plan_a()),
                                        ("a-17", ARCH_C.hub_plan_b()),
                                        ("a-21", ARCH_C.sync_api())],
        "architecture/13-data-meaning": [("a-07", ARCH_C.data_flow_future()),
                                         ("a-08", ARCH_C.catalog_asset_v2()),
                                         ("a-09", ARCH_C.future_stages_v2())],
        "architecture/06-ai-driven-future": [("a-36", switch(("いまの形", now_loops()), ("将来の形", future_loops()))),      # 図 A-36 と A-38
                                             ("a-37", glue_future()),
                                             ("a-11", ARCH_D.knowledge_model_v2()),
                                             ("a-12", ARCH_D.ai_steps())],
        # 2027-01-01 に 06 から移した: 専用の部品を作る流れ（A-10）とラインの素案（A-24）
        "architecture/09-blueprint-reading": [("a-10", ARCH_D.ai_blueprint()), ("a-24", ARCH_D.software_factory())],
        "architecture/11-env-and-operation": [("a-25", ARCH_D.env_loop_v2())],
        "system-implementation-design": [
            ("a-36", now_loops()),
            ("a-10", ARCH_D.ai_blueprint()),
            ("e-04", IMPL_D.stack_v2()),
            ("o-09", IMPL_D.impl_map()),
        ],
        # 2026-12-15 に親からサブ設計へ移した図
        "implementation/01-claude-code": [("o-05", IMPL_C.standard_units_v2())],
        "implementation/05-product-standards": [("o-08", IMPL_C.std_axes_v2())],
        "implementation/06-docs-generation": [("e-05", IMPL_D.doc_pipeline_v2())],
        "implementation/07-change-intake": [("o-04", IMPL_D.card_review_v2())],
        "implementation/08-agent-teams": [("a-26", IMPL_A.teams_overview_v2()), ("a-27", IMPL_B.bdd_loop_v2())],
        "implementation/11-requirements-team": [("a-30", IMPL_A.req_team_v2())],
        "implementation/13-design-team": [("a-31", IMPL_A.design_team_v2()), ("a-29", IMPL_B.design_trace_v2()), ("a-35", IMPL_B.ddl_flow_v2())],
        "implementation/14-migration-team": [("a-33", IMPL_B.case_types_v2()), ("a-34", IMPL_B.compare_flow_v2())],
        "implementation/15-harness-parts": [("a-32", IMPL_B.harness_parts_v2())],
        "implementation/16-project-repo": [("a-28", IMPL_B.repos_aws_v2())],
        "implementation/09-bdd-loop": [("a-27", IMPL_B.bdd_loop_v2())],
        "requirements-deliverables": [("r-03", OPS_B.phase_deliverables_v2())],
        "basics/01-erp-toha": [("b-01", IA.erp_solves()), ("b-02", IA.journal_sources())],
        "basics/03-master-rireki": [("b-16", IA.history_period())],
        "basics/04-invoice-denchoho": [("b-03", IA.tax_credit())],
        "basics/06-erp-landscape": [("y-02", IA.price_position()),
                                    ("y-04", IA.feature_matrix_v2())],
        "basics/30-seisan-gyomu": [("b-04", IB.seisan_overview()), ("b-05", IB.seisan_types_v2())],
        "pre-project-plan": [("n-01", OPS_B.week_plan_v2()), ("a-02", maturity_v2()),
                         ("a-20", a20)],
        "architecture/02-system": [("a-19", ARCH_A.system_layers())],
        "basics/60-metadata-hub": [("b-13", IB.hub_overview()),
                                   ("b-14", IB.claude_demo())],
        # 2027-01-01 に 60 を分けた: 続報の記事（B-15）は 61
        "basics/61-agent-data-platform": [("b-15", IB.agent_foundation())],
        "basics/31-seisan-kinou": [("b-06", IB.seisan_functions_v2()), ("b-07", IB.mrp_backward_v2()),
                                   ("b-08", IB.order_states_v2()), ("b-09", IB.cost_flow_v2())],
        "basics/32-seisan-flow": [("b-10", seisan_flow_all()), ("b-12", seisan_cycles_v2())],
    }
    # 文書の立ち位置は、全部の文書に同じ 1 枚を載せる
    for md in sorted(ERP.rglob("*.md")):
        slug = str(md.relative_to(ERP))[:-3]
        targets.setdefault(slug, []).insert(0, ("o-01", doc_map(slug)))
    n = 0
    for slug, items in targets.items():
        p = ERP / f"{slug}.md"
        if not p.exists():
            print(f"  skip (無し): {p}"); continue
        for did, svg in items:
            if inject(p, did, svg):
                print(f"  更新: {slug}.md ← {did}"); n += 1
            else:
                print(f"  マーカー無し or 変更なし: {slug}.md ← {did}")
    print(f"差し込み {n} 件")
