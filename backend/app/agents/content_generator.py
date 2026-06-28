"""Content Generation Agent - Generate articles, images, and video scripts"""

import json
from typing import List, Dict, Any, Optional
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate

from app.utils.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class ContentGeneratorAgent:
    """Content Generation Agent using LangChain"""

    def __init__(self):
        # Use DeepSeek if API key is set, otherwise fall back to OpenAI
        if settings.DEEPSEEK_API_KEY:
            self.llm = ChatDeepSeek(
                model=settings.DEEPSEEK_MODEL,
                api_key=settings.DEEPSEEK_API_KEY,
                temperature=0.7,
            )
        else:
            self.llm = ChatOpenAI(
                model=settings.OPENAI_MODEL,
                api_key=settings.OPENAI_API_KEY,
                temperature=0.7,
            )
        self._setup_prompts()

    def _setup_prompts(self):
        """Setup prompt templates for content generation"""

        # Article outline generation
        self.outline_prompt = PromptTemplate(
            template="""你是一个专业的技术文章作家。根据以下选题生成文章大纲。

选题：{topic}
类型：{content_type}
风格：{style}

请生成5-8个章节的大纲，每个章节包括：
- 章节标题
- 章节要点（2-3个）

请以JSON格式返回：
{{
    "outline": [
        {{"title": "章节标题", "points": ["要点1", "要点2"]}}
    ]
}}

只返回JSON，不要其他内容。""",
            input_variables=["topic", "content_type", "style"]
        )

        # Article content generation
        self.article_prompt = PromptTemplate(
            template="""你是一个专业的技术文章作家。根据提供的大纲撰写完整的文章。

选题：{topic}
大纲：{outline}
风格：{style}
目标读者：{audience}

写作要求：
1. 内容专业、准确、深入
2. 语言流畅、易懂
3. 适当使用例子和图示说明
4. 字数要求：约{word_count}字
5. 使用Markdown格式

请撰写完整的文章内容：""",
            input_variables=["topic", "outline", "style", "audience", "word_count"]
        )

        # Image prompt generation
        self.image_prompt = PromptTemplate(
            template="""你是一个AI图像提示词专家。根据描述生成详细的图像生成提示词。

描述：{description}
类型：{image_type}
风格：{style}

请生成详细的英文提示词，包含：
- 主体描述
- 背景设置
- 风格要求
- 色彩搭配
- 构图要求

请用英文返回提示词：""",
            input_variables=["description", "image_type", "style"]
        )

        # Video script generation
        self.video_script_prompt = PromptTemplate(
            template="""你是一个专业的视频脚本作家。根据选题生成视频脚本。

选题：{topic}
时长：{duration}秒
类型：{video_type}
风格：{style}

请生成完整的视频脚本，包括：
1. 开场白（10%时长）
2. 主题讲解（70%时长）
3. 总结和结尾（20%时长）

对于每个部分：
- 旁白文字
- 画面描述
- 时长

请以JSON格式返回：
{{
    "script": [
        {{"section": "开场", "duration": 30, "narration": "...", "visuals": "..."}},
        {{"section": "主题", "duration": 210, "narration": "...", "visuals": "..."}},
        {{"section": "总结", "duration": 60, "narration": "...", "visuals": "..."}}
    ],
    "total_duration": {duration}
}}

只返回JSON，不要其他内容。""",
            input_variables=["topic", "duration", "video_type", "style"]
        )

    def generate_outline(
        self,
        topic: str,
        content_type: str = "article",
        style: str = "technical"
    ) -> List[Dict[str, Any]]:
        """Generate article outline"""
        try:
            chain = self.outline_prompt | self.llm
            response = chain.invoke({
                "topic": topic,
                "content_type": content_type,
                "style": style
            })
            result = json.loads(response.content)
            return result.get("outline", [])
        except Exception as e:
            logger.error(f"Failed to generate outline: {e}")
            return []

    def generate_article(
        self,
        topic: str,
        outline: List[Dict[str, Any]],
        style: str = "technical",
        audience: str = "技术爱好者",
        word_count: int = 3000
    ) -> str:
        """Generate full article"""
        try:
            outline_text = json.dumps(outline, ensure_ascii=False)

            chain = self.article_prompt | self.llm
            response = chain.invoke({
                "topic": topic,
                "outline": outline_text,
                "style": style,
                "audience": audience,
                "word_count": word_count
            })

            return response.content

        except Exception as e:
            logger.error(f"Failed to generate article: {e}")
            return f"文章生成失败: {str(e)}"

    def generate_image_prompt(
        self,
        description: str,
        image_type: str = "illustration",
        style: str = "digital art"
    ) -> str:
        """Generate image prompt for AI image generators"""
        try:
            chain = self.image_prompt | self.llm
            response = chain.invoke({
                "description": description,
                "image_type": image_type,
                "style": style
            })
            return response.content
        except Exception as e:
            logger.error(f"Failed to generate image prompt: {e}")
            return description

    def generate_video_script(
        self,
        topic: str,
        duration: int = 300,
        video_type: str = "educational",
        style: str = "professional"
    ) -> Dict[str, Any]:
        """Generate video script"""
        try:
            chain = self.video_script_prompt | self.llm
            response = chain.invoke({
                "topic": topic,
                "duration": duration,
                "video_type": video_type,
                "style": style
            })
            result = json.loads(response.content)
            return result
        except Exception as e:
            logger.error(f"Failed to generate video script: {e}")
            return {"script": [], "total_duration": duration}

    def polish_article(
        self,
        content: str,
        instructions: str = "提升文章质量"
    ) -> str:
        """Polish existing article content"""
        try:
            polish_prompt = PromptTemplate(
                template="""请根据要求改进以下文章：

要求：{instructions}

文章内容：
{content}

请返回改进后的文章：""",
                input_variables=["instructions", "content"]
            )

            chain = polish_prompt | self.llm
            response = chain.invoke({
                "instructions": instructions,
                "content": content
            })
            return response.content

        except Exception as e:
            logger.error(f"Failed to polish article: {e}")
            return content


content_generator = ContentGeneratorAgent()
