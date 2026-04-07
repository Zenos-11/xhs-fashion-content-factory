#!/usr/bin/env python3
"""
选题雷达模块 - 基于热点监测和竞品分析，智能推荐爆款潜力选题
"""

import json
import random
from datetime import datetime
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class Topic:
    """选题数据结构"""
    id: str
    title: str
    category: str  # 选题类型：明星/穿搭/故事/品牌
    hot_score: int  # 热度分 0-100
    potential_score: int  # 爆款潜力分 0-100
    competition_level: str  # 竞争激烈程度: low/medium/high
    angle_suggestions: List[str]  # 切入角度建议
    related_keywords: List[str]  # 相关关键词
    estimated_performance: Dict[str, Any]  # 预估表现


class TopicRadar:
    """选题雷达 - 爆款选题发现引擎"""

    # 明星热点数据库（模拟，实际应接入实时API）
    CELEBRITY_HOTLIST = {
        "肖战": {"heat": 95, "events": ["米兰时装周", "新代言", "新剧路透"]},
        "王一博": {"heat": 92, "events": ["巴黎时装周", "电影路演", "新歌"]},
        "赵露思": {"heat": 88, "events": ["新剧开播", "私服街拍", "品牌活动"]},
        "迪丽热巴": {"heat": 90, "events": ["红毯造型", "综艺路透", "代言官宣"]},
        "全智贤": {"heat": 85, "events": ["新代言", "街拍", "采访"]},
        "谷爱凌": {"heat": 87, "events": ["比赛", "时尚活动", "采访"]},
    }

    # 时尚事件类型
    FASHION_EVENTS = [
        "时装周", "品牌活动", "代言官宣", "杂志封面",
        "红毯造型", "私服街拍", "新剧造型", "综艺路透",
        "采访金句", "社交媒体动态"
    ]

    # 选题切入角度
    ANGLE_TEMPLATES = {
        "明星向": [
            "{明星}这次{事件}，为何让{群体}集体{反应}？",
            "从{过去}到{现在}，{明星}的{领域}逆袭密码",
            "{数字}岁的{明星}，{反常识状态}怎么做到的？",
            "{明星}：{励志金句}",
            "{群体}都爱的{明星}，{具体行为}太{形容词}了"
        ],
        "穿搭向": [
            "{数字}个{穿搭技巧}，让你{收益}",
            "{场景}不会穿？{解决方案}",
            "{明星}同款{单品}，{穿搭效果}",
            "{人群}必看！{穿搭建议}",
            "{季节}穿搭公式：{数字}套{风格}搭配"
        ],
        "故事向": [
            "{人物}的{逆袭}故事：从{低谷}到{巅峰}",
            "{数字}岁的{人物}，{成就}背后的秘密",
            "被{负面评价}的{人物}，如何{逆袭}？",
            "{人物}：{励志金句}",
            "从{起点}到{终点}，{人物}只用了{时间}"
        ]
    }

    def __init__(self):
        self.generated_topics = []

    def scan_hotspots(self, category: str = "all", count: int = 10) -> List[Dict]:
        """
        扫描热点，发现潜在选题

        Args:
            category: 选题类别 (all/celebrity/fashion/brand)
            count: 返回数量

        Returns:
            热点列表
        """
        hotspots = []

        # 从明星热度榜生成热点
        for celebrity, data in self.CELEBRITY_HOTLIST.items():
            for event in data["events"]:
                hotspot = {
                    "type": "celebrity",
                    "subject": celebrity,
                    "event": event,
                    "heat_score": data["heat"],
                    "timestamp": datetime.now().isoformat()
                }
                hotspots.append(hotspot)

        # 按热度排序
        hotspots.sort(key=lambda x: x["heat_score"], reverse=True)

        return hotspots[:count]

    def generate_topics(self,
                       style: str = "明星时尚解读",
                       count: int = 5,
                       min_heat_score: int = 70) -> List[Topic]:
        """
        生成选题列表

        Args:
            style: 账号风格定位
            count: 生成数量
            min_heat_score: 最低热度分

        Returns:
            选题列表
        """
        topics = []
        hotspots = self.scan_hotspots(count=count * 2)

        category_map = {
            "明星时尚解读": "明星向",
            "明星穿搭解析": "穿搭向",
            "人物故事": "故事向",
            "品牌解读": "明星向"
        }

        content_category = category_map.get(style, "明星向")
        angle_templates = self.ANGLE_TEMPLATES.get(content_category, [])

        for i, hotspot in enumerate(hotspots[:count]):
            if hotspot["heat_score"] < min_heat_score:
                continue

            # 选择切入角度
            angle_template = random.choice(angle_templates) if angle_templates else "{subject}的{event}解析"

            # 填充变量生成标题
            title = self._fill_template(angle_template, hotspot)

            # 计算潜力分
            potential_score = self._calculate_potential(hotspot, style)

            # 生成角度建议
            angle_suggestions = self._generate_angles(hotspot, content_category)

            # 预估表现
            estimated = self._estimate_performance(potential_score, hotspot["heat_score"])

            topic = Topic(
                id=f"topic_{datetime.now().strftime('%Y%m%d')}_{i+1:03d}",
                title=title,
                category=content_category,
                hot_score=hotspot["heat_score"],
                potential_score=potential_score,
                competition_level=self._assess_competition(hotspot),
                angle_suggestions=angle_suggestions,
                related_keywords=self._extract_keywords(hotspot),
                estimated_performance=estimated
            )

            topics.append(topic)

        # 按潜力分排序
        topics.sort(key=lambda x: x.potential_score, reverse=True)

        return topics

    def _fill_template(self, template: str, hotspot: Dict) -> str:
        """填充模板变量"""
        variable_map = {
            "{明星}": hotspot.get("subject", "明星"),
            "{subject}": hotspot.get("subject", "明星"),
            "{事件}": hotspot.get("event", "最新动态"),
            "{event}": hotspot.get("event", "最新动态"),
            "{群体}": "时尚圈",
            "{反应}": "惊艳" if hotspot.get("heat_score", 0) > 90 else "关注",
            "{过去}": "青涩时期",
            "{现在}": "现在",
            "{数字}": str(random.choice([29, 35, 40, 49, 50])),
            "{反常识状态}": random.choice(["比儿媳还年轻", "状态吊打小花", "颜值逆生长"]),
            "{励志金句}": random.choice([
                "真正的强大是接受自己",
                "慢慢来比较快",
                "认真刻在自己的骨子里"
            ]),
            "{领域}": random.choice(["时尚", "穿搭", "事业"]),
            "{具体行为}": random.choice(["这次穿搭", "这个造型", "这个状态"]),
            "{形容词}": random.choice(["惊艳", "绝", "圈粉", "高级"])
        }

        result = template
        for key, value in variable_map.items():
            result = result.replace(key, value)

        return result

    def _calculate_potential(self, hotspot: Dict, style: str) -> int:
        """计算选题潜力分"""
        base_score = hotspot.get("heat_score", 50)

        # 风格匹配加分
        style_bonus = 10 if style in ["明星时尚解读", "人物故事"] else 5

        # 事件新鲜度加分（模拟）
        freshness_bonus = random.randint(5, 15)

        # 竞争程度减分
        competition_penalty = random.randint(0, 10)

        potential = base_score + style_bonus + freshness_bonus - competition_penalty
        return min(100, max(0, potential))

    def _generate_angles(self, hotspot: Dict, category: str) -> List[str]:
        """生成切入角度建议"""
        angles = []

        if category == "明星向":
            angles = [
                f"从{hotspot.get('subject', '明星')}的{hotspot.get('event', '造型')}看{random.choice(['时尚进化', '个人成长', '职业态度'])}",
                f"对比{hotspot.get('subject', '明星')}过往{hotspot.get('event', '风格')}的变化",
                f"解析{hotspot.get('subject', '明星')}这次{hotspot.get('event', '造型')}背后的{random.choice(['品牌策略', '个人态度', '时尚趋势'])}"
            ]
        elif category == "穿搭向":
            angles = [
                f"拆解{hotspot.get('subject', '明星')}的{hotspot.get('event', '穿搭')}公式",
                f"普通人如何借鉴{hotspot.get('subject', '明星')}的{hotspot.get('event', '风格')}",
                f"{hotspot.get('event', '穿搭')}的{random.choice(['平价替代', '不同身材适配', '场景转换'])}方案"
            ]
        else:  # 故事向
            angles = [
                f"{hotspot.get('subject', '人物')}的{hotspot.get('event', '经历')}背后的坚持",
                f"从{random.choice(['默默无闻', '备受质疑', '低谷期'])}到{hotspot.get('event', '成功')}",
                f"{hotspot.get('subject', '人物')}教会我们的{random.choice(['时尚态度', '人生哲学', '职业精神'])}"
            ]

        return angles[:3]

    def _extract_keywords(self, hotspot: Dict) -> List[str]:
        """提取相关关键词"""
        base_keywords = [
            hotspot.get("subject", ""),
            hotspot.get("event", ""),
            "时尚",
            "穿搭",
            "明星"
        ]

        # 添加场景关键词
        scene_keywords = random.sample(
            ["日常", "职场", "约会", "旅行", "街拍", "红毯", "综艺", "机场"],
            2
        )

        # 添加风格关键词
        style_keywords = random.sample(
            ["韩系", "法式", "日系", "复古", "简约", "高级", "甜美", "酷飒"],
            2
        )

        return list(set(base_keywords + scene_keywords + style_keywords))[:8]

    def _assess_competition(self, hotspot: Dict) -> str:
        """评估竞争程度"""
        heat = hotspot.get("heat_score", 50)

        if heat > 90:
            return "high"  # 竞争激烈，很多大V在做
        elif heat > 70:
            return "medium"  # 中等竞争，有差异化空间
        else:
            return "low"  # 竞争较小，蓝海机会

    def _estimate_performance(self, potential: int, heat: int) -> Dict[str, Any]:
        """预估内容表现"""
        # 基于潜力分和热度分预估
        base_likes = (potential + heat) * 10

        return {
            "estimated_likes": f"{base_likes:,}-{base_likes * 3:,}",
            "estimated_saves": f"{int(base_likes * 0.3):,}-{int(base_likes * 0.8):,}",
            "estimated_comments": f"{int(base_likes * 0.1):,}-{int(base_likes * 0.3):,}",
            "success_probability": f"{potential}%",
            "best_time_slots": ["12:30", "18:00", "20:00", "22:00"]
        }

    def export_to_json(self, topics: List[Topic], filepath: str):
        """导出选题到JSON文件"""
        data = [asdict(topic) for topic in topics]
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def generate_report(self, topics: List[Topic]) -> str:
        """生成选题报告"""
        report_lines = [
            "=" * 60,
            "📊 小红书时尚内容选题雷达报告",
            f"📅 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
            "=" * 60,
            ""
        ]

        for i, topic in enumerate(topics, 1):
            report_lines.extend([
                f"\n{'─' * 60}",
                f"🔥 选题 #{i}: {topic.title}",
                f"   类别: {topic.category} | 热度: {topic.hot_score}/100 | 潜力: {topic.potential_score}/100",
                f"   竞争程度: {topic.competition_level}",
                f"",
                f"   💡 切入角度建议:",
            ])

            for j, angle in enumerate(topic.angle_suggestions, 1):
                report_lines.append(f"      {j}. {angle}")

            report_lines.extend([
                f"",
                f"   🏷️ 相关关键词: {', '.join(topic.related_keywords)}",
                f"",
                f"   📈 预估表现:",
                f"      - 预估点赞: {topic.estimated_performance.get('estimated_likes', 'N/A')}",
                f"      - 预估收藏: {topic.estimated_performance.get('estimated_saves', 'N/A')}",
                f"      - 预估评论: {topic.estimated_performance.get('estimated_comments', 'N/A')}",
                f"      - 爆款概率: {topic.estimated_performance.get('success_probability', 'N/A')}",
                f"      - 最佳发布时间: {', '.join(topic.estimated_performance.get('best_time_slots', []))}",
            ])

        report_lines.extend([
            "",
            "=" * 60,
            "✅ 建议执行顺序:",
            "   1. 优先选择潜力分85+且竞争程度低的选题",
            "   2. 结合自身账号定位选择最匹配的角度",
            "   3. 参考预估表现设定合理的期望值",
            "   4. 在建议的最佳时间段发布内容",
            "=" * 60,
        ])

        return "\n".join(report_lines)


# 命令行接口
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="小红书选题雷达")
    parser.add_argument("--style", default="明星时尚解读", help="账号风格定位")
    parser.add_argument("--count", type=int, default=5, help="生成选题数量")
    parser.add_argument("--min-heat", type=int, default=70, help="最低热度分")
    parser.add_argument("--output", default="topics_report.txt", help="输出文件路径")
    parser.add_argument("--json", default=None, help="JSON导出路径")

    args = parser.parse_args()

    # 初始化雷达
    radar = TopicRadar()

    # 生成选题
    print(f"🎯 正在扫描热点，生成{args.count}个选题...")
    print(f"   账号风格: {args.style}")
    print(f"   最低热度: {args.min_heat}")
    print()

    topics = radar.generate_topics(
        style=args.style,
        count=args.count,
        min_heat_score=args.min_heat
    )

    # 生成报告
    report = radar.generate_report(topics)

    # 输出报告
    print(report)

    # 保存到文件
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"\n✅ 报告已保存至: {args.output}")

    # 导出JSON
    if args.json:
        radar.export_to_json(topics, args.json)
        print(f"✅ JSON数据已导出至: {args.json}")
