"""
小红书时尚内容工厂 (XHS Fashion Content Factory)

一个专为小红书时尚领域创作者设计的AI内容批量生产工具。

主要模块:
- topic_radar: 选题雷达 - 发现爆款潜力选题
- title_factory: 标题工厂 - 批量生成吸睛标题
- content_generator: 内容生成器 - 撰写高质量正文
- batch_producer: 批量生产器 - 一键生成多条内容

使用方法:
    from xhs_fashion_factory import BatchProducer

    producer = BatchProducer()
    result = producer.produce(
        account_style="明星时尚解读",
        count=10,
        content_type="明星解读"
    )

命令行使用:
    python -m xhs_fashion_factory.cli batch-producer --style "明星时尚解读" --count 10

版本: 1.0.0
作者: Claude Code
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Claude Code"
__license__ = "MIT"

from .topic_radar import TopicRadar, Topic
from .title_factory import TitleFactory, TitleFormula
from .content_generator import ContentGenerator, GeneratedContent, ContentType
from .batch_producer import BatchProducer

__all__ = [
    'TopicRadar',
    'Topic',
    'TitleFactory',
    'TitleFormula',
    'ContentGenerator',
    'GeneratedContent',
    'ContentType',
    'BatchProducer',
]
