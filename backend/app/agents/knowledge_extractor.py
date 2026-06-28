"""Knowledge Extraction Agent - LangGraph Workflow for extracting 4 elements from books"""

import json
import re
from typing import List, Dict, Any, Optional
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from pydantic.dataclasses import dataclass

from app.utils.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


# Pydantic models for structured output
class TerminologyExtract(BaseModel):
    term: str = Field(description="术语名称")
    definition: str = Field(description="术语定义")
    first_defined_chapter: Optional[str] = Field(description="首次定义的章节")
    related_terms: List[str] = Field(default_factory=list, description="相关术语")


class SchemaExtract(BaseModel):
    name: str = Field(description="图式名称")
    description: str = Field(description="图式描述")
    code_pattern: Optional[str] = Field(description="代码模式")
    location: str = Field(description="出现位置")


class MentalModelExtract(BaseModel):
    name: str = Field(description="心智模型名称")
    input_description: str = Field(description="输入描述")
    processing_steps: str = Field(description="处理步骤")
    output_description: str = Field(description="输出描述")
    side_effects: Optional[str] = Field(description="副作用")
    boundary_conditions: str = Field(description="边界条件")
    chapter_reference: str = Field(description="章节引用")


class FrameworkExtract(BaseModel):
    name: str = Field(description="框架名称")
    scope: str = Field(description="范围: entire_book/chapter/section")
    content: str = Field(description="框架内容")
    location: str = Field(description="位置: preface/introduction/summary/conclusion")


class ExtractionResult(BaseModel):
    terminologies: List[TerminologyExtract] = Field(default_factory=list)
    schemas: List[SchemaExtract] = Field(default_factory=list)
    mental_models: List[MentalModelExtract] = Field(default_factory=list)
    frameworks: List[FrameworkExtract] = Field(default_factory=list)


class KnowledgeExtractorAgent:
    """Knowledge Extraction Agent using LangGraph"""

    def __init__(self):
        # Use DeepSeek if API key is set, otherwise fall back to OpenAI
        if settings.DEEPSEEK_API_KEY:
            self.llm = ChatDeepSeek(
                model=settings.DEEPSEEK_MODEL,
                api_key=settings.DEEPSEEK_API_KEY,
                temperature=0.3,
            )
        else:
            self.llm = ChatOpenAI(
                model=settings.OPENAI_MODEL,
                api_key=settings.OPENAI_API_KEY,
                temperature=0.3,
            )
        self._setup_prompts()

    def _setup_prompts(self):
        """Setup prompt templates for each extraction type"""

        # Terminology extraction prompt
        self.terminology_prompt = PromptTemplate(
            template="""你是一个专业的知识提取专家。从以下书籍文本中提取术语表。

提取规则：
1. 术语必须是首次定义的名词、或反复出现且用于解释其他概念的名词
2. 排除：人名、地名、虚构对象、组织名
3. 术语应该是该领域的核心概念

书籍文本：
{text}

请以JSON格式返回提取的术语列表：
{{
    "terminologies": [
        {{
            "term": "术语名称",
            "definition": "术语定义（50字以内）",
            "first_defined_chapter": "首次定义章节",
            "related_terms": ["相关术语1", "相关术语2"]
        }}
    ]
}}

只返回JSON，不要其他内容。""",
            input_variables=["text"]
        )

        # Schema extraction prompt
        self.schema_prompt = PromptTemplate(
            template="""你是一个专业的知识提取专家。从以下书籍文本中提取图式。

提取规则：
1. 图式必须是至少出现2次且结构可复现的代码模式或逻辑模式
2. 典型例子："打开文件--读取--关闭"是一个图式
3. 可以是代码模板、设计模式、业务流程等

书籍文本：
{text}

请以JSON格式返回提取的图式：
{{
    "schemas": [
        {{
            "name": "图式名称",
            "description": "图式描述",
            "code_pattern": "代码模式或逻辑流程",
            "location": "出现章节"
        }}
    ]
}}

只返回JSON，不要其他内容。""",
            input_variables=["text"]
        )

        # Mental Model extraction prompt
        self.mental_model_prompt = PromptTemplate(
            template="""你是一个专业的知识提取专家。从以下书籍文本中提取心智模型。

提取规则：
心智模型必须能完整回答以下4个问题：
1. 输入是什么？
2. 处理步骤（因果关系）是什么？
3. 输出是什么？有什么副作用？
4. 边界条件（何时失效）是什么？

这四个要素缺一不可！

书籍文本：
{text}

请以JSON格式返回提取的心智模型：
{{
    "mental_models": [
        {{
            "name": "心智模型名称",
            "input_description": "输入是什么",
            "processing_steps": "处理步骤（因果）",
            "output_description": "输出是什么",
            "side_effects": "副作用（如果有）",
            "boundary_conditions": "边界条件/失效条件",
            "chapter_reference": "章节引用"
        }}
    ]
}}

只返回JSON，不要其他内容。""",
            input_variables=["text"]
        )

        # Framework extraction prompt
        self.framework_prompt = PromptTemplate(
            template="""你是一个专业的知识提取专家。从以下书籍文本中提取解释框架。

提取规则：
1. 解释框架是作者对整个领域或子领域的系统性看法
2. 通常出现在：前言、总结、绪论、章节开头/结尾
3. 必须是原作者的观点，不能自己发明
4. 应该是对整个领域有指导意义的框架

书籍文本：
{text}

请以JSON格式返回提取的解释框架：
{{
    "frameworks": [
        {{
            "name": "框架名称",
            "scope": "范围(entire_book/chapter/section)",
            "content": "框架内容",
            "location": "位置(preface/introduction/summary/conclusion)",
            "chapter_reference": "章节引用"
        }}
    ]
}}

只返回JSON，不要其他内容。""",
            input_variables=["text"]
        )

    def extract_terminologies(self, text: str) -> List[TerminologyExtract]:
        """Extract terminologies from text"""
        try:
            chain = self.terminology_prompt | self.llm
            response = chain.invoke({"text": text})
            result = json.loads(response.content)
            return [TerminologyExtract(**item) for item in result.get("terminologies", [])]
        except Exception as e:
            logger.error(f"Failed to extract terminologies: {e}")
            return []

    def extract_schemas(self, text: str) -> List[SchemaExtract]:
        """Extract schemas from text"""
        try:
            chain = self.schema_prompt | self.llm
            response = chain.invoke({"text": text})
            result = json.loads(response.content)
            return [SchemaExtract(**item) for item in result.get("schemas", [])]
        except Exception as e:
            logger.error(f"Failed to extract schemas: {e}")
            return []

    def extract_mental_models(self, text: str) -> List[MentalModelExtract]:
        """Extract mental models from text"""
        try:
            chain = self.mental_model_prompt | self.llm
            response = chain.invoke({"text": text})
            result = json.loads(response.content)
            return [MentalModelExtract(**item) for item in result.get("mental_models", [])]
        except Exception as e:
            logger.error(f"Failed to extract mental models: {e}")
            return []

    def extract_frameworks(self, text: str) -> List[FrameworkExtract]:
        """Extract frameworks from text"""
        try:
            chain = self.framework_prompt | self.llm
            response = chain.invoke({"text": text})
            result = json.loads(response.content)
            return [FrameworkExtract(**item) for item in result.get("frameworks", [])]
        except Exception as e:
            logger.error(f"Failed to extract frameworks: {e}")
            return []

    def extract_all(self, text: str) -> ExtractionResult:
        """Extract all 4 elements from text"""
        logger.info("Starting knowledge extraction...")

        terminologies = self.extract_terminologies(text)
        logger.info(f"Extracted {len(terminologies)} terminologies")

        schemas = self.extract_schemas(text)
        logger.info(f"Extracted {len(schemas)} schemas")

        mental_models = self.extract_mental_models(text)
        logger.info(f"Extracted {len(mental_models)} mental models")

        frameworks = self.extract_frameworks(text)
        logger.info(f"Extracted {len(frameworks)} frameworks")

        return ExtractionResult(
            terminologies=terminologies,
            schemas=schemas,
            mental_models=mental_models,
            frameworks=frameworks
        )

    def chunk_text(self, text: str, chunk_size: int = 5000, overlap: int = 500) -> List[str]:
        """Split text into chunks for processing"""
        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = start + chunk_size
            chunk = text[start:end]

            # Try to break at sentence boundary
            if end < text_length:
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                break_point = max(last_period, last_newline)
                if break_point > start + chunk_size // 2:
                    end = start + break_point + 1
                    chunk = text[start:end]

            chunks.append(chunk)
            start = end - overlap

        return chunks


# Singleton instance
knowledge_extractor = KnowledgeExtractorAgent()
