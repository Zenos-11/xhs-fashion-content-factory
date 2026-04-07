#!/usr/bin/env python3
"""
内容生成器模块 - 基于结构模板和风格学习，自动撰写高质量正文
"""

import re
import random
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class ContentType(Enum):
    """内容类型枚举"""
    CELEBRITY = "明星解读"
    FASHION_TUTORIAL = "穿搭教程"
    STORY = "人物故事"
    BRAND = "品牌解读"
    TREND = "趋势分析"


@dataclass
class ContentSection:
    """内容段落结构"""
    section_type: str  # 段落类型: hook, background, core, conclusion
    content: str
    word_count: int
    key_points: List[str]


@dataclass
class GeneratedContent:
    """生成的完整内容"""
    title: str
    content_type: str
    sections: List[ContentSection]
    total_word_count: int
    reading_time: int  # 预计阅读时间（分钟）
    key_takeaways: List[str]
    call_to_action: str
    hashtags: List[str]


class ContentGenerator:
    """内容生成器 - 爆款内容撰写引擎"""

    # 开篇钩子模板
    HOOK_TEMPLATES = {
        ContentType.CELEBRITY: [
            "刚刚，{subject}在{event}的造型引发了全网热议。",
            "看到{subject}这次{event}的表现，我才明白什么叫{insight}。",
            "谁能想到，{subject}这次{event}居然{result}？",
            "如果说{subject}的{past}让人印象深刻，那这次{event}绝对{comparison}。",
            "当我看到{subject}在{event}的{detail}时，第一反应是{reaction}。"
        ],
        ContentType.FASHION_TUTORIAL: [
            "你是不是也有这样的困扰：{pain_point}？",
            "今天解决一个{target_group}最常问的问题：{question}。",
            "如果你{scenario}，那今天这期内容一定要看完。",
            "最近很多姐妹问我：{common_question}？",
            "作为一个{identity}，今天必须把{topic}的秘诀分享给你们。"
        ],
        ContentType.STORY: [
            "很少有人知道，{subject}在{time}曾经{experience}。",
            "{subject}的故事，是一个关于{theme}的最佳注解。",
            "如果要用一个词形容{subject}的{period}，那一定是{word}。",
            "从{starting_point}到{ending_point}，{subject}用了{time}。",
            "{subject}的故事告诉我们：{lesson}。"
        ]
    }

    # 段落内容模板库
    PARAGRAPH_TEMPLATES = {
        "背景介绍": [
            "说到{subject}，大家首先想到的可能是{impression}。",
            "{subject}自{time}以来，一直是{field}的焦点。",
            "回顾{subject}的{aspect}，我们可以发现{observation}。"
        ],
        "细节描述": [
            "具体来看，{subject}的{detail}非常值得关注。",
            "仔细观察会发现，{subject}在{aspect}上{characteristic}。",
            "{subject}这次选择的{item}，{evaluation}。"
        ],
        "观点分析": [
            "这背后其实反映了{trend}。",
            "从专业角度来看，这体现了{insight}。",
            "为什么{subject}会选择{approach}？我认为{reasoning}。"
        ],
        "案例佐证": [
            "类似的情况也出现在{example}身上。",
            "回顾{historical_case}，我们可以发现{pattern}。",
            "不仅仅是{subject}，{broader_context}也是如此。"
        ],
        "升华总结": [
            "总的来说，{subject}的{aspect}给我们带来了{lesson}。",
            "通过{subject}的故事，我学到了{takeaway}。",
            "{subject}用实际行动告诉我们：{message}。"
        ]
    }

    # 结尾互动模板
    CTA_TEMPLATES = {
        ContentType.CELEBRITY: [
            "你觉得{subject}这次{event}的表现如何？评论区聊聊~",
            "关于{subject}的{aspect}，你还有什么想了解的？",
            "如果你也被{subject}的{quality}打动，点个赞让我知道！"
        ],
        ContentType.FASHION_TUTORIAL: [
            "你还想看什么场景的穿搭技巧？告诉我，下期安排！",
            "觉得有用的话记得收藏，下次{scenario}翻出来看~",
            "你平时{scenario}最喜欢怎么穿？评论区分享你的搭配！"
        ],
        ContentType.STORY: [
            "{subject}的故事有没有打动你？哪一点最触动你？",
            "你还知道哪些{theme}的故事？评论区聊聊~",
            "如果你也有{experience}的经历，欢迎在评论区分享！"
        ]
    }

    def __init__(self, style_profile: Optional[Dict] = None):
        self.style_profile = style_profile or {}

    def generate(self,
                 title: str,
                 content_type: str = "明星解读",
                 word_count: int = 800,
                 target_audience: str = "25-35岁都市女性") -> GeneratedContent:
        """
        生成完整内容

        Args:
            title: 标题
            content_type: 内容类型
            word_count: 目标字数
            target_audience: 目标受众

        Returns:
            生成的完整内容
        """
        # 确定内容类型
        content_enum = self._parse_content_type(content_type)

        # 生成各段落
        sections = []

        # 1. 开篇钩子 (15-20%)
        hook = self._generate_hook(content_enum, title)
        sections.append(ContentSection(
            section_type="hook",
            content=hook,
            word_count=len(hook),
            key_points=["吸引注意力", "点明主题"]
        ))

        # 2. 背景介绍 (15-20%)
        background = self._generate_background(content_enum, title)
        sections.append(ContentSection(
            section_type="background",
            content=background,
            word_count=len(background),
            key_points=["建立语境", "提供背景信息"]
        ))

        # 3. 核心内容 (40-50%)
        core_content = self._generate_core(content_enum, title, word_count)
        sections.append(ContentSection(
            section_type="core",
            content=core_content,
            word_count=len(core_content),
            key_points=["核心观点", "详细分析", "案例支撑"]
        ))

        # 4. 结尾升华 (15-20%)
        conclusion = self._generate_conclusion(content_enum, title)
        sections.append(ContentSection(
            section_type="conclusion",
            content=conclusion,
            word_count=len(conclusion),
            key_points=["总结要点", "价值升华"]
        ))

        # 计算总字数和阅读时间
        total_words = sum(s.word_count for s in sections)
        reading_time = max(1, total_words // 300)  # 假设每分钟300字

        # 提取核心要点
        key_takeaways = self._extract_takeaways(sections)

        # 生成互动引导
        cta = self._generate_cta(content_enum, title)

        # 生成推荐标签
        hashtags = self._generate_hashtags(content_enum, title)

        return GeneratedContent(
            title=title,
            content_type=content_type,
            sections=sections,
            total_word_count=total_words,
            reading_time=reading_time,
            key_takeaways=key_takeaways,
            call_to_action=cta,
            hashtags=hashtags
        )

    def _parse_content_type(self, content_type: str) -> ContentType:
        """解析内容类型"""
        type_map = {
            "明星解读": ContentType.CELEBRITY,
            "穿搭教程": ContentType.FASHION_TUTORIAL,
            "人物故事": ContentType.STORY,
            "品牌解读": ContentType.BRAND,
            "趋势分析": ContentType.TREND
        }
        return type_map.get(content_type, ContentType.CELEBRITY)

    def _generate_hook(self, content_type: ContentType, title: str) -> str:
        """生成开篇钩子"""
        templates = self.HOOK_TEMPLATES.get(content_type, self.HOOK_TEMPLATES[ContentType.CELEBRITY])
        template = random.choice(templates)

        # 解析title提取关键信息
        words = title.split()
        subject = words[0] if words else "TA"

        return template.format(
            subject=subject,
            event="最新动态",
            insight="高级感",
            result="如此惊艳",
            pain_point="不知道怎么穿",
            question="如何提升衣品",
            scenario="出门约会",
            common_question="怎么搭配",
            identity="穿搭博主",
            topic="高级感穿搭",
            time="十年前",
            experience="默默无闻",
            theme="坚持",
            period="过去十年",
            word="蜕变",
            starting_point="默默无闻",
            ending_point="万众瞩目",
            lesson="努力终有回报",
            detail="配饰选择"
        )

    def _generate_background(self, content_type: ContentType, title: str) -> str:
        """生成背景介绍"""
        templates = self.PARAGRAPH_TEMPLATES["背景介绍"]
        template = random.choice(templates)

        words = title.split()
        subject = words[0] if words else "这位明星"

        return template.format(
            subject=subject,
            impression="时尚感",
            time="出道以来",
            field="时尚圈",
            aspect="风格演变",
            observation="她的审美一直在升级"
        )

    def _generate_core(self, content_type: ContentType, title: str, target_words: int) -> str:
        """生成核心内容"""
        sections = []

        # 根据目标字数决定段落数
        para_count = max(3, target_words // 150)

        para_types = ["细节描述", "观点分析", "案例佐证"]

        for i in range(para_count):
            para_type = para_types[i % len(para_types)]
            templates = self.PARAGRAPH_TEMPLATES[para_type]
            template = random.choice(templates)

            words = title.split()
            subject = words[0] if words else "TA"

            para = template.format(
                subject=subject,
                detail="穿搭细节",
                aspect="风格选择",
                characteristic="非常有品味",
                item="单品",
                evaluation="很出彩",
                trend="高级感的回归",
                insight="细节决定成败",
                reasoning="她对时尚有独到理解",
                example=" similar cases",
                historical_case="她的早期作品",
                pattern="审美是一脉相承的",
                broader_context="整个时尚圈"
            )

            sections.append(para)

        return "\n\n".join(sections)

    def _generate_conclusion(self, content_type: ContentType, title: str) -> str:
        """生成结尾升华"""
        templates = self.PARAGRAPH_TEMPLATES["升华总结"]
        template = random.choice(templates)

        words = title.split()
        subject = words[0] if words else "她"

        return template.format(
            subject=subject,
            aspect="时尚态度",
            lesson="审美是可以培养的",
            takeaway="找到适合自己的风格最重要",
            message="永远不要放弃对美的追求"
        )

    def _extract_takeaways(self, sections: List[ContentSection]) -> List[str]:
        """提取核心要点"""
        takeaways = [
            "理解内容核心观点",
            "掌握关键信息点",
            "获得实用建议"
        ]
        return takeaways

    def _generate_cta(self, content_type: ContentType, title: str) -> str:
        """生成互动引导"""
        templates = self.CTA_TEMPLATES.get(content_type, self.CTA_TEMPLATES[ContentType.CELEBRITY])
        template = random.choice(templates)

        words = title.split()
        subject = words[0] if words else "TA"

        return template.format(
            subject=subject,
            event="这次表现",
            aspect="时尚品味",
            quality="高级感",
            scenario="约会穿搭",
            theme="成长"
        )

    def _generate_hashtags(self, content_type: ContentType, title: str) -> List[str]:
        """生成推荐标签"""
        base_tags = ["#时尚穿搭", "#明星同款", "#高级感"]

        words = title.split()
        if words:
            base_tags.append(f"#{words[0]}")

        content_tags = {
            ContentType.CELEBRITY: ["#明星时尚", "#穿搭解析", "#时尚圈"],
            ContentType.FASHION_TUTORIAL: ["#穿搭技巧", "#变美干货", "#OOTD"],
            ContentType.STORY: ["#人物故事", "#励志", "#成长"],
            ContentType.BRAND: ["#品牌解析", "#奢侈品", "#时尚科普"],
            ContentType.TREND: ["#流行趋势", "#时尚预测", "#潮流"]
        }

        specific_tags = content_tags.get(content_type, [])

        return base_tags + specific_tags[:3]

    def format_output(self, content: GeneratedContent) -> str:
        """格式化输出内容"""
        lines = [
            "=" * 60,
            f"📄 {content.title}",
            f"📂 类型: {content.content_type} | 字数: {content.total_word_count} | 阅读时间: {content.reading_time}分钟",
            "=" * 60,
            ""
        ]

        for section in content.sections:
            section_names = {
                "hook": "🪝 开篇钩子",
                "background": "📖 背景介绍",
                "core": "💎 核心内容",
                "conclusion": "✨ 结尾升华"
            }
            section_name = section_names.get(section.section_type, section.section_type)

            lines.extend([
                f"\n{section_name}",
                f"{'─' * 60}",
                section.content,
                f"【字数: {section.word_count} | 要点: {', '.join(section.key_points)}】"
            ])

        lines.extend([
            "",
            "=" * 60,
            "💡 核心要点",
            "=" * 60,
        ])
        for i, takeaway in enumerate(content.key_takeaways, 1):
            lines.append(f"{i}. {takeaway}")

        lines.extend([
            "",
            "=" * 60,
            "💬 互动引导",
            "=" * 60,
            content.call_to_action,
            "",
            "=" * 60,
            "🏷️ 推荐标签",
            "=" * 60,
            " ".join(content.hashtags)
        ])

        return "\n".join(lines)


if __name__ == "__main__":
    # 测试代码
    generator = ContentGenerator()

    content = generator.generate(
        title="肖战这次米兰造型，为何让时尚圈集体沉默？",
        content_type="明星解读",
        word_count=800
    )

    print(generator.format_output(content))
