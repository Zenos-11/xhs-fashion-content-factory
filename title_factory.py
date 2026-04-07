#!/usr/bin/env python3
"""
标题工厂模块 - 基于10种爆款标题公式，批量生成吸睛标题
"""

import random
import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class TitleFormula:
    """标题公式数据结构"""
    name: str
    type: str
    template: str
    examples: List[str]
    effectiveness_score: int  # 有效性评分 0-100
    best_for: List[str]  # 适用场景


class TitleFactory:
    """标题工厂 - 爆款标题生成引擎"""

    # 10大爆款标题公式
    TITLE_FORMULAS = [
        TitleFormula(
            name="悬念反差型",
            type="suspense",
            template="{主体}这次{行为}，为何让{群体}集体{反应}？",
            examples=[
                "肖战这次米兰造型，为何让时尚圈集体沉默？",
                "谷爱凌面对网暴的做法，让无数人沉默了"
            ],
            effectiveness_score=95,
            best_for=["明星解读", "热点事件", "争议话题"]
        ),
        TitleFormula(
            name="数字利益型",
            type="benefit",
            template="{数字}个{技巧}，让你{收益}",
            examples=[
                "3个韩系穿搭公式，让你气质翻倍",
                "5个买衣小技巧，让你身价翻倍"
            ],
            effectiveness_score=92,
            best_for=["穿搭教程", "变美技巧", "购物指南"]
        ),
        TitleFormula(
            name="年龄反差型",
            type="contrast",
            template="{数字}岁的{人物}，{反常识状态}怎么做到的？",
            examples=[
                "49岁贝嫂，看着比儿媳还年轻怎么做到的？",
                "60岁的章小蕙，活成女生不敢又渴望的样子"
            ],
            effectiveness_score=94,
            best_for=["人物故事", "抗衰话题", "励志向"]
        ),
        TitleFormula(
            name="逆袭成长型",
            type="growth",
            template="从{过去}到{现在}，{主体}的{领域}逆袭密码",
            examples=[
                "从万人嘲到万人迷，肖战的时尚逆袭密码",
                "被全网黑到顶奢宠儿，她做对了什么？"
            ],
            effectiveness_score=91,
            best_for=["人物传记", "品牌故事", "励志内容"]
        ),
        TitleFormula(
            name="情感共鸣型",
            type="emotion",
            template="{情感词}！{人物}的{经历}",
            examples=[
                "终于明白为什么全智贤能成为韩国第一女神",
                "战胜伤病、网暴和恐惧的谷爱凌，王者归来！"
            ],
            effectiveness_score=90,
            best_for=["情感故事", "正能量", "节日节点"]
        ),
        TitleFormula(
            name="身份标签型",
            type="identity",
            template="{身份}都{行为}的{事物}，{效果}",
            examples=[
                "富婆都在买的香奈儿，到底有多值？",
                "时尚博主私藏的穿搭技巧，今天全公开"
            ],
            effectiveness_score=88,
            best_for=["种草内容", "好物推荐", "圈层营销"]
        ),
        TitleFormula(
            name="对比选择型",
            type="comparison",
            template="{A} vs {B}：{对比点}",
            examples=[
                "辛芷蕾 vs 孙俪：谁才是真正的大女主？",
                "20岁穿搭 vs 30岁穿搭：差别竟然这么大"
            ],
            effectiveness_score=87,
            best_for=["评测内容", "风格对比", "人群细分"]
        ),
        TitleFormula(
            name="揭秘爆料型",
            type="reveal",
            template="{主体}的{秘密}，{效果}",
            examples=[
                "明星私藏的抗衰秘诀，今天全公开",
                "爱马仕柜姐不会告诉你的配货技巧"
            ],
            effectiveness_score=89,
            best_for=["知识科普", "行业内幕", "技巧分享"]
        ),
        TitleFormula(
            name="场景痛点型",
            type="scenario",
            template="{场景}不会{行为}？{解决方案}",
            examples=[
                "约会不知道穿什么？3套Look直接抄",
                "职场穿搭太老气？5个细节年轻10岁"
            ],
            effectiveness_score=86,
            best_for=["场景穿搭", "解决方案", "实用指南"]
        )
    ]

    def __init__(self):
        self.generated_titles = []

    def generate_titles(self,
                       topic: str,
                       count: int = 10,
                       content_type: str = "明星解读",
                       style: Optional[str] = None) -> List[Dict]:
        """
        基于主题批量生成标题

        Args:
            topic: 主题/话题
            count: 生成数量
            content_type: 内容类型
            style: 指定风格（可选）

        Returns:
            标题列表，包含标题文本、公式类型、预期效果评分
        """
        titles = []

        # 根据内容类型选择适用的公式
        applicable_formulas = self._select_formulas(content_type)

        # 确保每种公式都有机会被使用
        formulas_cycle = applicable_formulas * ((count // len(applicable_formulas)) + 1)

        for i in range(count):
            formula = formulas_cycle[i % len(formulas_cycle)]

            # 使用公式生成标题
            title_text = self._generate_title_from_formula(formula, topic)

            # 计算预期效果评分
            effectiveness = self._calculate_effectiveness(formula, content_type)

            title_data = {
                "id": f"title_{i+1:03d}",
                "text": title_text,
                "formula": formula.name,
                "formula_type": formula.type,
                "effectiveness_score": effectiveness,
                "best_for": formula.best_for,
                "reasoning": self._generate_reasoning(formula, title_text)
            }

            titles.append(title_data)

        # 按效果评分排序
        titles.sort(key=lambda x: x["effectiveness_score"], reverse=True)

        return titles

    def _select_formulas(self, content_type: str) -> List[TitleFormula]:
        """根据内容类型选择合适的公式"""
        type_mapping = {
            "明星解读": ["suspense", "contrast", "growth", "emotion"],
            "穿搭教程": ["benefit", "scenario", "identity", "comparison"],
            "人物故事": ["growth", "emotion", "contrast", "reveal"],
            "品牌解读": ["reveal", "identity", "suspense", "comparison"],
            "热点事件": ["suspense", "emotion", "contrast", "growth"]
        }

        target_types = type_mapping.get(content_type, ["suspense", "benefit", "contrast"])

        selected = []
        for formula in self.TITLE_FORMULAS:
            if formula.type in target_types:
                selected.append(formula)

        # 如果匹配太少，补充高效果的公式
        if len(selected) < 4:
            for formula in self.TITLE_FORMULAS:
                if formula not in selected and formula.effectiveness_score > 90:
                    selected.append(formula)
                    if len(selected) >= 4:
                        break

        return selected

    def _generate_title_from_formula(self, formula: TitleFormula, topic: str) -> str:
        """使用公式生成标题"""
        template = formula.template

        # 根据topic解析变量
        # 这里简化处理，实际应该更智能地解析topic
        words = topic.split()
        subject = words[0] if words else "明星"
        event = words[-1] if len(words) > 1 else "最新动态"

        # 填充模板
        variable_map = {
            "{主体}": subject,
            "{人物}": subject,
            "{明星}": subject,
            "{主体": subject,
            "{人物": subject,
            "{明星": subject,
            "{行为}": event,
            "{事件}": event,
            "{过去": "过去",
            "{现在": "现在",
            "{领域": "时尚",
            "{群体": "时尚圈",
            "{反应": "惊艳",
            "{数字": str(random.choice([3, 5, 7, 29, 35, 40, 49])),
            "{技巧": "穿搭技巧",
            "{收益": "气质翻倍",
            "{反常识状态": "越活越年轻",
            "{情感词": "惊艳",
            "{经历": "逆袭故事",
            "{身份": "时尚博主",
            "{场景": "约会",
            "{A}": "A",
            "{B}": "B",
            "{对比点": "对比",
            "{秘密": "秘密",
            "{效果": "效果",
            "{解决方案": "解决方案"
        }

        result = template
        for key, value in variable_map.items():
            if key in result:
                result = result.replace(key, value)

        # 清理未替换的变量
        result = re.sub(r'\{[^}]+\}', '', result)

        return result.strip()

    def _calculate_effectiveness(self, formula: TitleFormula, content_type: str) -> int:
        """计算标题预期效果评分"""
        base_score = formula.effectiveness_score

        # 内容类型匹配加分
        if content_type in formula.best_for:
            base_score += 5

        # 随机波动（模拟实际效果的不确定性）
        variance = random.randint(-5, 5)

        return min(100, max(0, base_score + variance))

    def _generate_reasoning(self, formula: TitleFormula, title: str) -> str:
        """生成标题推荐理由"""
        reasonings = {
            "suspense": f"采用悬念反差结构，利用'为何'引发好奇，适合制造话题性",
            "benefit": f"明确的数字+利益点，让用户一眼看到价值，收藏率高",
            "contrast": f"年龄/状态反差制造冲击，满足用户对'逆龄'的好奇",
            "growth": f"成长逆袭叙事，情感共鸣强，容易引发转发讨论",
            "emotion": f"情感触发词开头，快速抓住注意力，适合感性内容",
            "identity": f"身份标签精准定位人群，制造圈层归属感",
            "comparison": f"对比结构激发讨论欲，评论区互动率高",
            "reveal": f"揭秘爆料满足窥探欲，适合干货/内幕内容",
            "scenario": f"场景化痛点切入，精准解决用户需求"
        }

        return reasonings.get(formula.type, "符合爆款标题特征，预期效果良好")

    def analyze_title(self, title: str) -> Dict:
        """分析已有标题的爆款潜力"""
        analysis = {
            "title": title,
            "length": len(title),
            "has_number": bool(re.search(r'\d', title)),
            "has_question": '?' in title or '？' in title,
            "has_exclamation": '!' in title or '！' in title,
            "emotional_words": [],
            "matched_formulas": [],
            "improvement_suggestions": []
        }

        # 检测情感词
        emotional_keywords = ["惊艳", "绝了", "逆天", "封神", "宝藏", "炸裂", "破防"]
        for word in emotional_keywords:
            if word in title:
                analysis["emotional_words"].append(word)

        # 匹配公式
        for formula in self.TITLE_FORMULAS:
            # 简化匹配逻辑
            if formula.type == "suspense" and ('为何' in title or '怎么' in title):
                analysis["matched_formulas"].append(formula.name)
            elif formula.type == "benefit" and re.search(r'\d+个', title):
                analysis["matched_formulas"].append(formula.name)
            elif formula.type == "contrast" and ('岁' in title or '比' in title):
                analysis["matched_formulas"].append(formula.name)

        # 生成改进建议
        if not analysis["has_number"]:
            analysis["improvement_suggestions"].append("建议加入具体数字，如'3个技巧'、'49岁'")

        if not analysis["has_question"] and not analysis["has_exclamation"]:
            analysis["improvement_suggestions"].append("建议加入问号或感叹号增强情绪")

        if len(analysis["emotional_words"]) == 0:
            analysis["improvement_suggestions"].append("建议加入情感触发词，如'惊艳'、'绝了'")

        if len(title) < 10:
            analysis["improvement_suggestions"].append("标题过短，建议补充更多信息点")
        elif len(title) > 30:
            analysis["improvement_suggestions"].append("标题过长，建议精简核心信息")

        return analysis


# 命令行接口
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="小红书标题工厂")
    parser.add_argument("--topic", required=True, help="内容主题")
    parser.add_argument("--type", default="明星解读", help="内容类型")
    parser.add_argument("--count", type=int, default=10, help="生成数量")
    parser.add_argument("--analyze", help="分析已有标题")

    args = parser.parse_args()

    factory = TitleFactory()

    if args.analyze:
        # 分析模式
        print(f"📊 分析标题: {args.analyze}\n")
        analysis = factory.analyze_title(args.analyze)

        print(f"📏 标题长度: {analysis['length']} 字")
        print(f"🔢 包含数字: {'✅' if analysis['has_number'] else '❌'}")
        print(f"❓ 包含问号: {'✅' if analysis['has_question'] else '❌'}")
        print(f"❗ 包含感叹号: {'✅' if analysis['has_exclamation'] else '❌'}")
        print(f"💝 情感词: {', '.join(analysis['emotional_words']) if analysis['emotional_words'] else '无'}")
        print(f"🎯 匹配的公式: {', '.join(analysis['matched_formulas']) if analysis['matched_formulas'] else '无'}")

        if analysis['improvement_suggestions']:
            print(f"\n💡 改进建议:")
            for i, suggestion in enumerate(analysis['improvement_suggestions'], 1):
                print(f"   {i}. {suggestion}")
    else:
        # 生成模式
        print(f"🏭 标题工厂启动\n")
        print(f"📌 主题: {args.topic}")
        print(f"📂 类型: {args.type}")
        print(f"🔢 数量: {args.count}\n")
        print("=" * 60)

        titles = factory.generate_titles(
            topic=args.topic,
            content_type=args.type,
            count=args.count
        )

        print(f"\n✅ 成功生成 {len(titles)} 个标题\n")

        for i, title in enumerate(titles, 1):
            print(f"{'─' * 60}")
            print(f"#{i:02d} 📝 {title['text']}")
            print(f"    📐 公式: {title['formula']} ({title['formula_type']})")
            print(f"    ⭐ 效果评分: {title['effectiveness_score']}/100")
            print(f"    🎯 适用: {', '.join(title['best_for'])}")
            print(f"    💡 推荐理由: {title['reasoning']}")
            print()
