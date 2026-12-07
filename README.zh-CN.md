# Carton Orbit 中文使用说明

把已验收的闭盒 Blender 模型导出为客户看稿视频：**先左右绕一圈，再上下绕一圈，全程闭盒**。默认前后各6秒，共12秒，1920×1080、24fps、288帧。

## 需要准备

- Windows、PowerShell 7及以上（命令为`pwsh`）。
- Blender，已在4.5 LTS上验证。
- FFmpeg，包含`libx264`编码器。
- 已确认贴图和面位的闭盒`.blend`，Z向上、正面朝-Y，有活动正交相机。先打包贴图，盒体应是场景中唯一参与取景的可渲染网格，地面等请排除。输入当前姿态必须已经闭合。

本工具不从刀模建模、不自动修复贴图，也不做纸厚、粘口叠层或碰撞验收。

## 安装到 Codex

下载或克隆仓库，把其中的`carton-orbit`目录复制到用户的Codex技能目录（Windows通常为`%USERPROFILE%/.codex/skills/`）。保留目录下的`SKILL.md`和`scripts`。也可以直接使用仓库脚本。

向Codex这样提出任务即可：

> 使用 Carton Orbit，把这份验收过的闭盒模型先左右绕一圈，再上下绕一圈，检查顶盖和底面文字方向，另存1080p MP4，原稿和模型别动。

同时提供本地模型、确认彩稿或面位参考，以及一个尚不存在的输出目录。资料充分时无需中间确认。

## 一条命令运行

在仓库根目录运行，示例路径请换成自己的实际路径：

```powershell
pwsh -File ./carton-orbit/scripts/Run.ps1 `
  -Model 'C:/work/approved-box.blend' `
  -Artwork 'C:/work/approved-artwork.ai' `
  -Output 'C:/work/new-review' `
  -Blender 'C:/Program Files/Blender Foundation/Blender 4.5/blender.exe' `
  -FFmpeg 'C:/tools/ffmpeg.exe'
```

`-Model`和`-Output`必填。`-Artwork`可选，只用于前后SHA256校验，不会自动接入贴图。Blender、FFmpeg如果已经在PATH里，可省略相应参数；缺少依赖会报错。输出目录必须不存在，以免覆盖已有视频。

`-TopRoll`和`-BottomRoll`是顶盖、底面观看角度修正，默认均为0度。例如正对顶盖时需要转180度，可增加`-TopRoll 180`；必须逐单检查，不要照抄其他盒模的参数。

## 自动检查和输出

脚本只在内存中移动相机，不保存Blender模型，也不推进折叠时间轴。自动完成：

- 按可渲染盒体的包围盒取景。
- 288帧渲染前逐帧核对盒体世界坐标几何摘要，阻止混入开合或变形。
- 检查0至287连续PNG齐全，导出H.264 MP4并完整解码，核验1080p和288帧。
- 核对指定模型和彩稿前后SHA256不变。

新目录中包括：`待核对_1080p.mp4`、`顶盖核对.png`、`底面核对.png`、`frames/`、`input-before.json`、`input-after.json`、`closed-pose.json`、`verification.json`以及渲染/解码日志。

## 文字方向必须实际看图

由Codex或操作者对照确认彩稿查看正面、两侧、背面，以及第180帧顶盖和第252帧底面，分别判断是否倒置、镜像、面位贴错。视频能解码、文件哈希不变，都不能代替文字方向检查。

- 图文本身正确，只是观看方向倒置：调整`TopRoll`或`BottomRoll`，用新目录重跑。
- 图文本身镜像：在模型副本修UV，不能靠转相机解决；不要改原模型。
- 正对顶底时应能正常阅读；绕到其他方向时文字随相机转动是正常现象。

自动流程成功后，状态仍为`awaiting_visual_review`。实际看图通过后，在本地另存`visual-review.json`，写清参考版本、查看帧、检查者和观察结果，再把待核对视频改为正式交付名；可同步将`verification.json`状态改为`passed_visual_review`。未看图或无法确定时保留未验证，不自动宣称通过。

## 常见问题与边界

- 盒子太小或偏离中心：检查是否把地面或其他可渲染网格算进了包围盒。
- 顶底贴图丢失：先在Blender确认贴图并打包，再交给工具。
- 提示输出目录存在：换一个新目录，不清空旧成果。
- 需要macOS/Linux：使用英文README的底层命令，自行完成等价校验；本一键入口只验证了Windows PowerShell。
- 几何不动只能说明姿态没变，不代表物理闭盒、实体零穿模或生产可用。

## 隐私与授权

代码和说明按MIT免费开源，允许商用；Blender、FFmpeg各自授权另行适用。脚本不上传输入或输出。客户彩稿、模型、贴图、视频和验收记录都应放在仓库外，禁止随开源发布；`.gitignore`只是辅助，发布前仍要检查实际提交文件。

仓库不附客户示例、模型或视频，也不附旧版技能ZIP；需要下载时使用GitHub的Code → Download ZIP，取得当前版本。
