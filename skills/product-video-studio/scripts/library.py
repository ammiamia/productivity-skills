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


def templates(root):
    if not root.is_dir():
        raise ValueError("请先创建或指定已有产品目录")
    target = root / "Templates"
    target.mkdir(exist_ok=True)
    tables = {
        "references": "产品 受众 平台 语言 形式 目的 来源链接 观看日期 状态 主参考或局部 首个结果秒 人物占比 镜头时间码 停顿与字幕 结尾 借用点 排除项",
        "takes": "产品 人物版本 任务编号 授权范围 提示词版本 专名读法 台词 变量 文件 问题时间码 静音观察 只听音频 同步合看 修复 结论",
        "replica": "参考编号 来源 观看区间 观察方式 段号 原片入秒 原片出秒 信息作用 画面与动作 语音与切点 字幕与声音 保留手法 本次替换 产品与镜头编号 证据状态 拟剪入秒 拟剪出秒 成片入秒 成片出秒 差异原因 复核状态",
        "shots": "集号 成片入秒 成片出秒 产品 功能编号 版本 文件 源入秒 源出秒 倍速 裁切 口播 实际动作 可见结果 证据 声音 字幕",
        "cover-references": "编号 产品 视频类型 展示位置 比例 来源链接 截图位置 频道 原标题 观察日期 用户原话 状态 首要焦点 主体构图 人物表现 文字与断行 字形与对比 背景与界面 标题关系 借鉴点 排除项",
        "covers": "集号 版本 平台 形式 参考编号 改动 标题 封面文案 主图 授权 色板 字体 裁切检查 小图可读性 导出文件 候选帧秒 状态",
        "learnings": "产品 集号 版本 平台 发布日期 观察区间 流量来源 指标 分母 样本量 观测值 用户反馈 假设 单一改动 结论",
    }
    for name, fields in tables.items():
        path = target / (name + ".csv")
        if not path.exists():
            with path.open("x", encoding="utf-8-sig", newline="") as f:
                csv.writer(f).writerow(fields.split())
    release = target / "release.md"
    if not release.exists():
        with release.open("x", encoding="utf-8") as f:
            f.write("""# 发布包记录

产品 / 集号 / 版本 / 平台 / 语言 / 日期
受众任务 / 主要承诺 / 证据镜头与时间码
推荐标题 / 备选标题 / 封面编号与候选帧
描述首句 / 步骤或工具顺序 / 已核验链接 / 单一行动建议
推广关系与合成内容披露 / 素材、声音及音乐授权
导出参数 / 成片、无字版、字幕、封面与工程位置

以下逐项填通过、待修、未检查或不适用，并注明问题时间码。
- 版本、功能、价格与数据口径
- 全片静音阅读、界面隐私、字幕安全区
- 只听语音、专名发音、音量和底噪
- 正常速度音画、转场、首尾及解码
- 缩略图和目标裁切、标题与实际结果一致
- 目标平台当前封面能力、发布权限和披露要求
- 发布状态、确认链接与复盘日期
""")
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
    for p in (create, check, sub.add_parser("templates")):
        p.add_argument("root", type=Path)
    args = parser.parse_args()
    base = args.root.resolve()
    try:
        if args.action == "templates":
            sys.exit(templates(base))
        sys.exit(init(base, args.product) if args.action == "init" else audit(base, args.ids))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
