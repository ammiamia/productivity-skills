"""Create a private product library or check a Chinese clip index without modifying it."""
import argparse
import csv
import sys
from pathlib import Path

FIELDS = "编号 模块 功能 状态 说明 横版 竖版 关键帧 录制日期 版本 入口 动作 可见结果 英文配音参考".split()


def init(root, product):
    root.mkdir(parents=True, exist_ok=False)
    for name in ("Wide", "Shorts", "PNG", "Edits"):
        (root / name).mkdir()
    with (root / "index.csv").open("x", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerow(FIELDS)
    for file, sections in {
        "product": ["官网与版本", "观众与渠道", "核心任务与排除项", "授权与素材位置", "已认可与否决的选择"],
        "presenter": ["人物编号、版本与状态", "授权范围与主参考", "固定形象与声音", "台词、动作与试片反馈"],
        "rhythm": ["形式与参考", "分段时间和镜头编号", "出镜和字幕位置", "反馈与验证数据"],
    }.items():
        (root / (file + ".md")).write_text(
            "# " + product + "".join("\n\n## " + s for s in sections) + "\n", encoding="utf-8")
    return 0


def audit(root, ids):
    with (root / "index.csv").open(encoding="utf-8-sig", newline="") as f:
        table = csv.DictReader(f)
        if not set(("编号", "状态", "横版", "竖版", "关键帧")).issubset(table.fieldnames or []):
            raise ValueError("缺少索引字段")
        rows = {}
        for row in table:
            key = (row["编号"] or "").strip()
            if not key or key in rows:
                raise ValueError("编号为空或重复 " + key)
            rows[key] = row
    if not rows and not ids:
        raise ValueError("索引为空")
    issues = 0
    for key in ids or rows:
        row = rows.get(key, {})
        status = row.get("状态") or "缺失"
        problems = []
        if status not in ("实录", "补充镜头"):
            problems.append("需核实或补齐")
        if not any((row.get(k) or "").strip() for k in ("横版", "竖版")):
            problems.append("无视频")
        for field in ("横版", "竖版", "关键帧"):
            value = (row.get(field) or "").strip()
            if not value:
                continue
            path = (root / value).resolve()
            if Path(value).is_absolute() or not path.is_relative_to(root):
                problems.append(field + "路径越界")
            elif not path.is_file() or not path.stat().st_size:
                problems.append(field + "缺失或空文件")
        issues += bool(problems)
        print(key, status, row.get("功能", ""), " / ".join(problems) or "文件存在，待核画面", row.get("说明", ""))
    return int(issues > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    create = sub.add_parser("init")
    create.add_argument("--product", required=True)
    check = sub.add_parser("audit")
    check.add_argument("--ids", nargs="+")
    for p in (create, check):
        p.add_argument("root", type=Path)
    args = parser.parse_args()
    base = args.root.resolve()
    try:
        sys.exit(init(base, args.product) if args.action == "init" else audit(base, args.ids))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
