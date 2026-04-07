#!/usr/bin/env python3
"""
小红书时尚内容工厂 - 命令行接口
"""

import sys
import argparse
from pathlib import Path

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from topic_radar import TopicRadar
from title_factory import TitleFactory
from content_generator import ContentGenerator
from batch_producer import BatchProducer


def cmd_topic_radar(args):
    """选题雷达命令"""
    radar = TopicRadar()

    print(f"🎯 选题雷达启动")
    print(f"   账号风格: {args.style}")
    print(f"   生成数量: {args.count}")
    print(f"   最低热度: {args.min_heat}")
    print("=" * 60 + "\n")

    topics = radar.generate_topics(
        style=args.style,
        count=args.count,
        min_heat_score=args.min_heat
    )

    report = radar.generate_report(topics)
    print(report)

    if args.output:
        radar.export_to_json(topics, args.output)
        print(f"\n✅ 数据已导出: {args.output}")


def cmd_title_factory(args):
    """标题工厂命令"""
    factory = TitleFactory()

    print(f"🏭 标题工厂启动")
    print(f"   主题: {args.topic}")
    print(f"   类型: {args.type}")
    print(f"   数量: {args.count}")
    print("=" * 60 + "\n")

    titles = factory.generate_titles(
        topic=args.topic,
        content_type=args.type,
        count=args.count
    )

    print(f"✅ 成功生成 {len(titles)} 个标题\n")

    for i, title in enumerate(titles, 1):
        print(f"{'─' * 60}")
        print(f"#{i:02d} 📝 {title['text']}")
        print(f"    📐 公式: {title['formula']} ({title['formula_type']})")
        print(f"    ⭐ 效果评分: {title['effectiveness_score']}/100")
        print(f"    💡 推荐理由: {title['reasoning']}")
        print()


def cmd_content_generator(args):
    """内容生成器命令"""
    generator = ContentGenerator()

    print(f"✍️  内容生成器启动")
    print(f"   标题: {args.title}")
    print(f"   类型: {args.type}")
    print(f"   字数: {args.words}")
    print("=" * 60 + "\n")

    content = generator.generate(
        title=args.title,
        content_type=args.type,
        word_count=args.words
    )

    output = generator.format_output(content)
    print(output)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"\n✅ 内容已保存: {args.output}")


def cmd_batch_producer(args):
    """批量生产命令"""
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


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        prog='xhs-fashion-factory',
        description='小红书时尚内容工厂 - 批量生产爆款内容',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 生成选题
  python cli.py topic-radar --style "明星时尚解读" --count 5

  # 生成标题
  python cli.py title-factory --topic "肖战米兰时装周" --count 10

  # 生成内容
  python cli.py content-generator --title "标题" --type "明星解读" --words 800

  # 批量生产
  python cli.py batch-producer --style "明星时尚解读" --count 10
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # topic-radar 命令
    topic_parser = subparsers.add_parser('topic-radar', help='选题雷达 - 发现爆款选题')
    topic_parser.add_argument('--style', default='明星时尚解读', help='账号风格定位')
    topic_parser.add_argument('--count', type=int, default=5, help='生成数量')
    topic_parser.add_argument('--min-heat', type=int, default=70, help='最低热度分')
    topic_parser.add_argument('--output', help='JSON导出路径')
    topic_parser.set_defaults(func=cmd_topic_radar)

    # title-factory 命令
    title_parser = subparsers.add_parser('title-factory', help='标题工厂 - 批量生成爆款标题')
    title_parser.add_argument('--topic', required=True, help='内容主题')
    title_parser.add_argument('--type', default='明星解读', help='内容类型')
    title_parser.add_argument('--count', type=int, default=10, help='生成数量')
    title_parser.set_defaults(func=cmd_title_factory)

    # content-generator 命令
    content_parser = subparsers.add_parser('content-generator', help='内容生成器 - 撰写完整正文')
    content_parser.add_argument('--title', required=True, help='文章标题')
    content_parser.add_argument('--type', default='明星解读', help='内容类型')
    content_parser.add_argument('--words', type=int, default=800, help='目标字数')
    content_parser.add_argument('--output', help='输出文件路径')
    content_parser.set_defaults(func=cmd_content_generator)

    # batch-producer 命令
    batch_parser = subparsers.add_parser('batch-producer', help='批量生产 - 一键生成多条内容')
    batch_parser.add_argument('--style', default='明星时尚解读', help='账号风格定位')
    batch_parser.add_argument('--type', default='明星解读', help='内容类型')
    batch_parser.add_argument('--count', type=int, default=10, help='生产数量')
    batch_parser.add_argument('--output', help='输出目录')
    batch_parser.set_defaults(func=cmd_batch_producer)

    # 解析参数
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return

    # 执行命令
    args.func(args)


if __name__ == '__main__':
    main()
