# 小红书时尚内容工厂 (XHS Fashion Content Factory)

一个专为小红书时尚领域创作者设计的AI内容批量生产工具，基于爆款规律和数据驱动，帮助创作者高效产出优质内容。

## 核心能力

- **选题雷达**: 基于热点监测和竞品分析，智能推荐爆款潜力选题
- **标题工厂**: 套用10种经过验证的爆款标题公式，批量生成吸睛标题
- **内容生成器**: 基于结构模板和风格学习，自动撰写高质量正文
- **标签优化器**: 分析同类爆款标签，推荐精准流量标签组合
- **发布助手**: 提供最佳发布时间建议和完整发布流程指导
- **批量生产**: 一键批量生成多条完整内容，效率提升10倍

## 适用对象

- 小红书时尚博主
- MCN机构内容团队
- 品牌方内容运营
- 时尚领域自媒体创作者

## 安装要求

- Python 3.8+
- Claude Desktop 或 Claude CLI
- 可选: 小红书自动化工具 (用于自动发布)

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/Zenos-11/xhs-fashion-content-factory.git
cd xhs-fashion-content-factory

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置API密钥
export ANTHROPIC_API_KEY="your-api-key"

# 4. 启动使用
claude skills load xhs-fashion-content-factory
```

## 使用示例

### 单个功能使用

```bash
# 生成选题
skill xhs-fashion-content-factory topic-radar --style "明星时尚解读" --count 5

# 生成标题
skill xhs-fashion-content-factory title-factory --topic "肖战米兰时装周" --count 10

# 生成内容
skill xhs-fashion-content-factory content-generator --title "标题" --type "明星解读"
```

### 批量生产（推荐）

```bash
# 一键生成10条完整内容
skill xhs-fashion-content-factory batch-producer \
  --account-style "明星时尚解读" \
  --count 10 \
  --output-dir "./content-batch-20240101"
```

输出结果：
```
content-batch-20240101/
├── 001-肖战米兰造型解析/
│   ├── title.txt           # 主标题
│   ├── titles-alt.txt      # 备选标题
│   ├── content.md          # 完整正文
│   ├── tags.txt            # 推荐标签
│   ├── cover-prompt.txt    # 封面图AI提示词
│   └── publish-guide.md    # 发布指导
├── 002-全智贤最新代言/
│   └── ...
└── summary.csv             # 汇总数据表
```

## 核心概念

### 爆款内容公式

本工具基于对小红书时尚领域1000+爆款的深度分析，提炼出以下核心公式：

**明星向爆款 = 热点明星 × 反常识角度 × 深度解读 × 情感共鸣**

**穿搭向爆款 = 具体场景 × 明确数字 × 简单可复制 × 视觉吸引力**

**故事向爆款 = 励志人物 × 逆袭过程 × 数据成果 × 价值观输出**

### 内容质量评估体系

每条生成的内容都会经过以下维度评估：

| 维度 | 权重 | 评估标准 |
|------|------|----------|
| 标题吸引力 | 25% | 是否包含数字、悬念、利益点 |
| 内容完整性 | 20% | 结构是否完整，逻辑是否清晰 |
| 用户价值 | 20% | 是否提供实用信息或情感共鸣 |
| 平台适配 | 15% | 是否符合小红书调性和规范 |
| 差异化 | 20% | 是否有独特角度，避免同质化 |

## 高级功能

### 1. 风格迁移学习

可以学习指定账号的内容风格：

```bash
skill xhs-fashion-content-factory learn-style \
  --account-name "雍哥聊时尚" \
  --sample-count 50 \
  --output-profile "yongge-style.json"
```

后续生成内容时可以使用该风格：

```bash
skill xhs-fashion-content-factory content-generator \
  --style-profile "yongge-style.json" \
  ...
```

### 2. A/B测试支持

生成多个版本进行测试：

```bash
skill xhs-fashion-content-factory ab-test \
  --topic "肖战米兰时装周" \
  --variants 3 \
  --test-method "title"  # 或 "cover", "content"
```

### 3. 竞品监控系统

```bash
skill xhs-fashion-content-factory competitor-monitor \
  --accounts "雍哥聊时尚,麦时尚的小火柴" \
  --alert-threshold 10000  # 点赞超过1万提醒
```

## 配置说明

### 配置文件 `config.yaml`

```yaml
# API配置
anthropic:
  api_key: "${ANTHROPIC_API_KEY}"
  model: "claude-sonnet-4-5-20251101"
  max_tokens: 8000

# 内容生成配置
content:
  default_style: "时尚解读"
  min_word_count: 500
  max_word_count: 1500
  include_emojis: true
  include_hashtags: true

# 小红书配置
xiaohongshu:
  auto_publish: false  # 是否自动发布（需要额外配置）
  publish_time_slots:
    - "08:00"
    - "12:30"
    - "18:00"
    - "21:00"

# 风格配置
style_profiles:
  - name: "雍哥聊时尚"
    characteristics: ["深度解读", "人物故事", "价值观输出"]
    tone: "知性"
  - name: "麦时尚的小火柴"
    characteristics: ["明星穿搭", "品牌解析", "趋势解读"]
    tone: "专业"
```

## 限制与注意事项

### 平台合规

1. **内容原创性**: 生成的内容仅供参考，发布前需人工审核，避免侵权或违规内容
2. **广告标识**: 涉及商业合作的内容需按规定标注"合作"或"广告"
3. **敏感内容**: 避免生成涉及政治、色情、暴力的内容

### 技术限制

1. **API限制**: 受限于Claude API的调用频率和token限制
2. **实时性**: 无法获取实时热点，需结合外部工具
3. **图片生成**: 无法直接生成图片，只提供AI绘图提示词

### 最佳实践

1. **人工审核**: 所有AI生成内容必须经过人工审核再发布
2. **分批测试**: 新账号先小批量测试，验证效果后再扩大规模
3. **数据追踪**: 建立内容效果追踪表，持续优化生成策略
4. **风格迭代**: 定期用新爆款数据更新风格模型

## 故障排除

### 常见问题

**Q: 生成的内容质量不稳定怎么办？**
A: 检查输入参数是否完整，尝试使用更详细的风格配置文件，或降低生成内容的长度。

**Q: 标题不够吸引人？**
A: 在`title-factory`命令中使用`--style`参数指定具体的爆款标题风格，如"悬念型"或"利益型"。

**Q: 内容被平台判定违规？**
A: 检查是否包含敏感词，是否涉及未经证实的明星八卦，建议增加人工审核环节。

**Q: API调用成本太高？**
A: 减少`max_tokens`参数，使用更短的prompt，或降低批量生成的频率。

## 更新日志

### v1.0.0 
- 初始版本发布
- 支持选题雷达、标题工厂、内容生成器、标签优化器、发布助手五大模块
- 支持批量生产功能
- 支持风格迁移学习

### 计划功能
- [ ] 接入实时热点API
- [ ] 支持多平台内容适配（抖音、快手、视频号）
- [ ] 集成AI图片生成能力
- [ ] 支持自动化A/B测试
- [ ] 提供可视化数据看板

## 贡献与支持

如有问题或建议，欢迎提交Issue或Pull Request。

---

**免责声明**: 本工具仅用于提升内容创作效率，生成的内容需经过人工审核。使用者需对发布内容的真实性、合法性负责，遵守小红书平台规则和相关法律法规。
