# 一键组装已备好的镜头和英文旁白

需要 Python 3.10+、FFmpeg 含 libass、ffprobe 和同一仓库的 shorts-production、viral-product-shorts 脚本。只调用渲染和验收程序，不引入其他栏目的内容规则。独立安装时用 --skills 指向仓库 skills 目录。

将 [合成测试结构](example.json) 复制到本期项目，逐行改成真实证据和本地素材。它只演示字段，不代表成片时长或可用素材。脚本不自动联网找证据、录屏、生成声音或授权音乐。由执行者先完成这些任务。不能将 example.org、占位文字或测试画面带入交付。

- 每行对应一个短句和一段视频。阶段按 hook、case、proof、angle、page、test 顺序，可在每段连续增加任意行。分别代表悬念、商品、依据、卖法、页面和测试。
- video 和 audio 为相对 JSON 的本地文件。video_start、audio_start、duration 和封面 cover 均以秒计。连续旁白使用同一文件和递增偏移。先按语音切点对齐 30 fps，每行控制一至两行可读字幕。默认居中裁切 720×1280，桌面录屏须事先重构取景。原始镜头音轨不会自动混入。
- source 填公开证据链接，note 写采集日期、口径、演示动作和权限。推断或自拟实验注明性质并指向所基于的页面。脚本只检查字段，不能验证链接内容。发布稿四段依次为标题、描述、话题、逗号分隔标签。
- 在技能目录执行，输出必须是新目录。检查模式也会写计划文件。

~~~sh
python scripts/build.py /project/episode.json /project/check1 --check
python scripts/build.py /project/episode.json /project/v1
~~~

复核 Review.mp4、Preview.mp4、Cover.jpg、English.srt、Publish.txt。Evidence.json、manifest.json 和时间表含内部路径及研究记录，仅供本机重剪。保留输入项目，改版用新目录。
