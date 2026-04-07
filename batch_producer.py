#!/usr/bin/env python3
"""
批量生产模块 - 一键批量生成多条完整内容，效率提升10倍
"""

import os
import json
import csv
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import asdict

from topic_radar import TopicRadar, Topic
from title_factory import TitleFactory
from content_generator import ContentGenerator, GeneratedContent


class BatchProducer:
    """批量生产器 - 内容生产线"""

    def __init__(self):
        self.topic_radar = TopicRadar()
        self.title_factory = TitleFactory()
        self.content_generator = ContentGenerator()

    def produce(self,
                account_style: str,
                count: int = 10,
                content_type: str = "明星解读",
                output_dir: Optional[str] = None,
                include_images: bool = False) -> Dict[str, Any]:
        """
        批量生成内容

        Args:
            account_style: 账号风格定位
            count: 生成数量
            content_type: 内容类型
            output_dir: 输出目录
            include_images: 是否包含AI绘图提示词

        Returns:
            生产报告
        """
        print(f"🚀 启动批量生产模式")
        print(f"   账号风格: {account_style}")
        print(f"   内容类型: {content_type}")
        print(f"   生产数量: {count}")
        print(f"   开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

        # 创建输出目录
        if output_dir is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_dir = f"content_batch_{timestamp}"

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # 生成选题
        print(f"\n📡 Step 1: 生成选题...")
        topics = self.topic_radar.generate_topics(
            style=account_style,
            count=count
        )
        print(f"   ✓ 成功生成 {len(topics)} 个选题")

        # 为每个选题生成完整内容
        produced_contents = []

        for i, topic in enumerate(topics, 1):
            print(f"\n📝 Step 2.{i}: 处理选题 #{i} - {topic.title[:30]}...")

            try:
                # 生成标题变体
                print(f"   ├─ 生成标题变体...")
                titles = self.title_factory.generate_titles(
                    topic=topic.title,
                    content_type=content_type,
                    count=5
                )
                best_title = titles[0]["text"] if titles else topic.title
                print(f"   │  ✓ 选定标题: {best_title[:40]}...")

                # 生成正文
                print(f"   ├─ 生成正文内容...")
                content = self.content_generator.generate(
                    title=best_title,
                    content_type=content_type,
                    word_count=800
                )
                print(f"   │  ✓ 正文完成，共 {content.total_word_count} 字")

                # 保存到文件
                print(f"   ├─ 保存内容文件...")
                content_dir = output_path / f"{i:03d}_{self._safe_filename(best_title[:20])}"
                content_dir.mkdir(exist_ok=True)

                self._save_content(content, content_dir, titles, topic)
                print(f"   │  ✓ 已保存至: {content_dir}")

                # 记录生产信息
                produced_info = {
                    "index": i,
                    "title": best_title,
                    "topic": asdict(topic),
                    "word_count": content.total_word_count,
                    "reading_time": content.reading_time,
                    "output_dir": str(content_dir),
                    "alt_titles": [t["text"] for t in titles[1:]]
                }
                produced_contents.append(produced_info)

                print(f"   └─ ✅ 选题 #{i} 处理完成\n")

            except Exception as e:
                print(f"   └─ ❌ 处理失败: {str(e)}\n")
                continue

        # 生成汇总报告
        print("=" * 60)
        print(f"\n📊 批量生产完成!")
        print(f"   成功生成: {len(produced_contents)}/{count} 条内容")
        print(f"   输出目录: {output_path.absolute()}")
        print(f"   完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # 生成汇总CSV
        self._generate_summary_csv(produced_contents, output_path)

        # 生成报告文件
        report = self._generate_report(produced_contents, account_style, content_type)
        report_path = output_path / "production_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"   详细报告: {report_path}")

        return {
            "total_requested": count,
            "total_produced": len(produced_contents),
            "success_rate": len(produced_contents) / count if count > 0 else 0,
            "output_directory": str(output_path.absolute()),
            "produced_contents": produced_contents,
            "report_path": str(report_path)
        }

    def _safe_filename(self, text: str) -> str:
        """生成安全的文件名"""
        # 移除非法字符
        safe = re.sub(r'[\\/*?:"<>|]', "", text)
        # 限制长度
        safe = safe[:50]
        # 移除首尾空格
        safe = safe.strip()
        return safe or "content"

    def _save_content(self,
                      content: GeneratedContent,
                      content_dir: Path,
                      alt_titles: List[Dict],
                      topic: Topic):
        """保存内容到文件"""

        # 1. 主标题文件
        with open(content_dir / "title.txt", 'w', encoding='utf-8') as f:
            f.write(content.title)

        # 2. 备选标题
        with open(content_dir / "titles_alt.txt", 'w', encoding='utf-8') as f:
            for i, t in enumerate(alt_titles[1:], 1):
                f.write(f"备选{i}: {t['text']}\n")
                f.write(f"  公式: {t['formula']}\n")
                f.write(f"  评分: {t['effectiveness_score']}/100\n\n")

        # 3. 完整正文
        with open(content_dir / "content.md", 'w', encoding='utf-8') as f:
            f.write(f"# {content.title}\n\n")
            for section in content.sections:
                section_titles = {
                    "hook": "## 开篇",
                    "background": "## 背景",
                    "core": "## 核心内容",
                    "conclusion": "## 总结"
                }
                f.write(f"{section_titles.get(section.section_type, '## 内容')}\n\n")
                f.write(f"{section.content}\n\n")

        # 4. 推荐标签
        with open(content_dir / "tags.txt", 'w', encoding='utf-8') as f:
            f.write(" ".join(content.hashtags))

        # 5. 封面图AI提示词
        with open(content_dir / "cover_prompt.txt", 'w', encoding='utf-8') as f:
            f.write(self._generate_cover_prompt(content, topic))

        # 6. 发布指导
        with open(content_dir / "publish_guide.md", 'w', encoding='utf-8') as f:
            f.write(self._generate_publish_guide(content, topic))

    def _generate_cover_prompt(self, content: GeneratedContent, topic: Topic) -> str:
        """生成封面图AI提示词"""
        return f"""# 小红书封面图AI绘图提示词

## 主题
{content.title[:30]}...

## 风格建议
- 整体风格: 时尚高级感
- 色调: 柔和明亮，偏暖色调
- 构图: 主体突出，背景简洁

## 主体描述
{topic.title}

## 细节要求
- 人物表情自然，有感染力
- 服装细节清晰，质感突出
- 光影柔和，有层次感
- 适当留白，适合添加文字

## 参考提示词（复制到Midjourney/SD）
Fashion editorial style, elegant and sophisticated,
soft natural lighting, clean background,
high-end fashion photography, 8k, detailed
"""

    def _generate_publish_guide(self, content: GeneratedContent, topic: Topic) -> str:
        """生成发布指导"""
        best_times = topic.estimated_performance.get('best_time_slots', ['12:30', '18:00', '20:00', '22:00'])

        return f"""# 小红书发布指导

## 📌 内容信息
- 标题: {content.title}
- 类型: {content.content_type}
- 字数: {content.total_word_count}
- 预估阅读时间: {content.reading_time}分钟

## ⏰ 最佳发布时间
推荐时段（按优先级）:
{chr(10).join([f'{i+1}. {time}' for i, time in enumerate(best_times[:4])])}

## 🏷️ 推荐标签
{' '.join(content.hashtags)}

## 💬 互动引导
{content.call_to_action}

## 📝 发布前检查清单
- [ ] 标题是否有吸引力？
- [ ] 正文是否有错别字？
- [ ] 图片是否清晰美观？
- [ ] 标签是否添加完整？
- [ ] 最佳发布时间是否确定？

## 📊 发布后首小时策略
1. **10分钟内**: 回复前3条评论，营造活跃氛围
2. **30分钟内**: 查看数据表现，准备第二波互动
3. **60分钟内**: 根据数据决定是否加热（投薯条）

## 🎯 预期数据表现
- 预估点赞: {topic.estimated_performance.get('estimated_likes', 'N/A')}
- 预估收藏: {topic.estimated_performance.get('estimated_saves', 'N/A')}
- 预估评论: {topic.estimated_performance.get('estimated_comments', 'N/A')}
- 爆款概率: {topic.estimated_performance.get('success_probability', 'N/A')}

---

**备注**: 以上数据为基于历史数据的预估，实际表现会受多种因素影响。建议发布后密切关注数据变化，及时调整策略。
"""

    def _generate_summary_csv(self, produced_contents: List[Dict], output_path: Path):
        """生成汇总CSV"""
        csv_path = output_path / "summary.csv"

        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            # 写入表头
            writer.writerow([
                '序号', '标题', '类型', '字数', '阅读时间(分钟)',
                '预估点赞', '预估收藏', '预估评论', '爆款概率',
                '输出目录'
            ])

            # 写入数据
            for content in produced_contents:
                topic = content.get('topic', {})
                est = topic.get('estimated_performance', {})

                writer.writerow([
                    content['index'],
                    content['title'][:50] + '...' if len(content['title']) > 50 else content['title'],
                    content.get('topic', {}).get('category', '未知'),
                    content['word_count'],
                    content['reading_time'],
                    est.get('estimated_likes', 'N/A'),
                    est.get('estimated_saves', 'N/A'),
                    est.get('estimated_comments', 'N/A'),
                    est.get('success_probability', 'N/A'),
                    content['output_dir']
                ])

        print(f"   📊 汇总表格: {csv_path}")

    def _generate_report(self,
                        produced_contents: List[Dict],
                        account_style: str,
                        content_type: str) -> str:
        """生成生产报告"""

        report = f"""# 小红书时尚内容批量生产报告

## 📋 生产概览

| 项目 | 数值 |
|------|------|
| 生产时间 | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} |
| 账号风格 | {account_style} |
| 内容类型 | {content_type} |
| 计划产量 | {len(produced_contents) + (100-len(produced_contents)) if len(produced_contents) < 100 else len(produced_contents)} |
| 实际产量 | {len(produced_contents)} |
| 成功率 | {len(produced_contents) / (len(produced_contents) + 1) * 100:.1f}% |

## 📦 产出清单

"""

        for i, content in enumerate(produced_contents, 1):
            topic = content.get('topic', {})
            est = topic.get('estimated_performance', {})

            report += f"""### {i}. {content['title'][:40]}...

- **类型**: {topic.get('category', '未知')}
- **字数**: {content['word_count']} 字
- **预估阅读时间**: {content['reading_time']} 分钟
- **预估互动数据**:
  - 点赞: {est.get('estimated_likes', 'N/A')}
  - 收藏: {est.get('estimated_saves', 'N/A')}
  - 评论: {est.get('estimated_comments', 'N/A')}
- **爆款概率**: {est.get('success_probability', 'N/A')}
- **输出目录**: `{content['output_dir']}`

---

"""

        report += f"""## 📊 数据分析

### 选题分布

根据生成的内容分析，本次生产的选题主要集中在以下领域：

- **明星解读**: {len([c for c in produced_contents if c.get('topic', {}).get('category') == '明星向'])} 条
- **穿搭教程**: {len([c for c in produced_contents if c.get('topic', {}).get('category') == '穿搭向'])} 条
- **人物故事**: {len([c for c in produced_contents if c.get('topic', {}).get('category') == '故事向'])} 条

### 爆款潜力评估

| 潜力等级 | 数量 | 占比 |
|----------|------|------|
| 高潜力 (90-100分) | {len([c for c in produced_contents if c.get('topic', {}).get('potential_score', 0) >= 90])} | {len([c for c in produced_contents if c.get('topic', {}).get('potential_score', 0) >= 90)]) / len(produced_contents) * 100:.1f}% |
| 中高潜力 (80-89分) | {len([c for c in produced_contents if 80 <= c.get('topic', {}).get('potential_score', 0) < 90])} | {len([c for c in produced_contents if 80 <= c.get('topic', {}).get('potential_score', 0) < 90)]) / len(produced_contents) * 100:.1f}% |
| 中等潜力 (70-79分) | {len([c for c in produced_contents if 70 <= c.get('topic', {}).get('potential_score', 0) < 80])} | {len([c for c in produced_contents if 70 <= c.get('topic', {}).get('potential_score', 0) < 80)]) / len(produced_contents) * 100:.1f}% |

## 🎯 后续建议

### 发布策略

1. **发布顺序**: 优先发布"高潜力"内容，建立账号权重后再发布中等潜力内容
2. **发布时间**: 建议按照每篇内容的最佳发布时间段进行发布
3. **发布频率**: 建议每日发布1-2篇，保持账号活跃度

### 内容优化

1. **标题优化**: 可根据备选标题进行A/B测试，选择点击率最高的版本
2. **封面优化**: 根据生成的AI绘图提示词制作高质量封面图
3. **标签优化**: 结合实时热点调整标签，增加曝光机会

### 数据追踪

建议建立内容数据追踪表，记录以下指标：
- 发布时间
- 初始数据（发布后1小时/3小时/24小时）
- 最终数据（发布后7天）
- 转化率（粉丝增长、私信咨询等）

通过数据反馈持续优化内容策略，提升爆款率。

---

**报告生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**生成工具**: 小红书时尚内容工厂 v1.0.0
"""

        return report


# 命令行接口
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="小红书内容批量生产器")
    parser.add_argument("--style", default="明星时尚解读", help="账号风格")
    parser.add_argument("--type", default="明星解读", help="内容类型")
    parser.add_argument("--count", type=int, default=10, help="生产数量")
    parser.add_argument("--output", default=None, help="输出目录")

    args = parser.parse_args()

    producer = BatchProducer()
    result = producer.produce(
        account_style=args.style,
        count=args.count,
        content_type=args.type,
        output_dir=args.output
    )

    print("\n" + "=" * 60)
    print("✅ 批量生产完成!")
    print(f"   成功: {result['total_produced']}/{result['total_requested']}")
    print(f"   目录: {result['output_directory']}")
    print(f"   报告: {result['report_path']}")
    print("=" * 60)
