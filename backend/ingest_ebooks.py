"""
ingest_ebooks.py — 扫描 EPUB 目录，解析+提取知识元素，写入 SQLite
"""
import os
import sys
import io
from pathlib import Path

# 设置 UTF-8 编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 添加项目根到 path
sys.path.insert(0, os.path.dirname(__file__))

from app.models.database import SessionLocal, engine, Base
from app.models.book import Book, BookStatus, VectorStatus
from app.models.knowledge import Terminology, Schema, MentalModel, InterpretationFramework
from app.services.file_parser import file_parser
from app.agents.knowledge_extractor import knowledge_extractor
from app.utils.logger import setup_logging

setup_logging()

EBOOK_ROOT = "D:\\dedaoshujiguanli\\dedao-dl-windows-amd64\\output\\Ebook"


def ingest_all(max_books: int = 0):
    """扫描 eBook 目录，提取知识元素
    Args:
        max_books: 最多处理几本书。0=不限制。
    """
    # 初始化数据库表
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    total_books = 0
    total_terms = 0
    total_schemas = 0
    total_models = 0
    total_frameworks = 0

    # 遍历所有分类目录
    if not os.path.exists(EBOOK_ROOT):
        print(f"[X] 目录不存在: {EBOOK_ROOT}")
        print("请确认 EPUB 书籍目录路径是否正确")
        db.close()
        return

    categories = sorted(os.listdir(EBOOK_ROOT))
    for cat in categories:
        cat_path = os.path.join(EBOOK_ROOT, cat)
        if not os.path.isdir(cat_path) or cat == "images":
            continue

        epub_files = [f for f in os.listdir(cat_path) if f.lower().endswith(".epub")]
        if not epub_files:
            continue

        print(f"\n[{cat}] - {len(epub_files)} books")

        for epub_name in sorted(epub_files):
            # 限制处理数量（测试用）
            if max_books > 0 and total_books >= max_books:
                print(f"\n[STOP] 已达上限 {max_books} 本，停止")
                db.close()
                _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks)
                return

            epub_path = os.path.join(cat_path, epub_name)

            # 解析书名和作者（从文件名提取 ID_书名_作者.epub）
            name_without_ext = os.path.splitext(epub_name)[0]  # 去掉 .epub
            # 格式: ID_书名_作者.epub
            # 有些文件名可能没有作者
            parts = name_without_ext.split("_", 2)
            book_id_str = parts[0] if len(parts) >= 1 else ""
            title = parts[1] if len(parts) >= 2 else name_without_ext
            author = parts[2] if len(parts) >= 3 else ""

            # 检查是否已导入（用 book_id_str 作为 isbn 标记）
            existing = db.query(Book).filter(Book.isbn == book_id_str).first()
            if existing:
                print(f"  [SKIP] {title} - 已导入，跳过")
                continue

            print(f"  [BOOK] {title} ({book_id_str})...", end=" ", flush=True)

            try:
                # 1. 解析 EPUB
                parsed = file_parser.parse_epub(epub_path)

                if parsed.get("error"):
                    print(f"[X] 解析失败: {parsed['error']}")
                    continue

                # 2. 创建 Book 记录
                book = Book(
                    title=title,
                    author=author,
                    isbn=book_id_str,
                    summary=parsed.get("content", "")[:500],
                    file_url=epub_path,
                    total_chapters=len(parsed.get("chapters", [])),
                    status=BookStatus.PROCESSING,
                    vector_status=VectorStatus.PENDING,
                )
                db.add(book)
                db.commit()
                db.refresh(book)

                # 3. 知识提取
                content = parsed.get("content", "")
                # 截取前 10000 字作为样本（避免 token 太长）
                sample = content[:10000]
                if len(content) > 10000:
                    sample += content[-1000:]  # 加一点结尾内容

                if not sample.strip():
                    print(f"[WARN] 书籍内容为空，跳过")
                    book.status = BookStatus.FAILED
                    db.commit()
                    continue

                result = knowledge_extractor.extract_all(sample)

                # 4. 保存提取结果
                # 术语
                for term in result.terminologies:
                    db.add(Terminology(
                        book_id=book.id,
                        term=term.term,
                        definition=term.definition,
                        first_defined_chapter=term.first_defined_chapter,
                        related_terms=term.related_terms,
                        occurrence_count=len(term.related_terms) + 1,
                    ))

                # 图式
                for schema in result.schemas:
                    db.add(Schema(
                        book_id=book.id,
                        name=schema.name,
                        description=schema.description,
                        code_pattern=schema.code_pattern,
                        occurrence_locations=[schema.location],
                        recurrence_count=1,
                    ))

                # 心智模型
                for model in result.mental_models:
                    db.add(MentalModel(
                        book_id=book.id,
                        name=model.name,
                        input_description=model.input_description,
                        processing_steps=model.processing_steps,
                        output_description=model.output_description,
                        side_effects=model.side_effects or "",
                        boundary_conditions=model.boundary_conditions,
                        chapter_reference=model.chapter_reference,
                    ))

                # 解释框架
                for fw in result.frameworks:
                    db.add(InterpretationFramework(
                        book_id=book.id,
                        name=fw.name,
                        scope=fw.scope,
                        content=fw.content,
                        location=fw.location,
                        chapter_reference=fw.location,  # 使用 location 作为参考
                    ))

                book.status = BookStatus.COMPLETED
                db.commit()

                total_books += 1
                total_terms += len(result.terminologies)
                total_schemas += len(result.schemas)
                total_models += len(result.mental_models)
                total_frameworks += len(result.frameworks)

                print(f"[OK] T={len(result.terminologies)} S={len(result.schemas)} M={len(result.mental_models)} F={len(result.frameworks)}")

            except Exception as e:
                db.rollback()
                print(f"[ERROR] 错误: {e}")
                import traceback
                traceback.print_exc()

    db.close()
    _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks)


def _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks):
    print(f"\n{'='*50}")
    print(f"[STATS] 处理完成！")
    print(f"   书籍: {total_books} 本")
    print(f"   术语: {total_terms} 个")
    print(f"   图式: {total_schemas} 个")
    print(f"   心智模型: {total_models} 个")
    print(f"   解释框架: {total_frameworks} 个")
    print(f"{'='*50}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="扫描并提取 EPUB 书籍知识元素")
    parser.add_argument("--limit", type=int, default=0,
                        help="限制处理数量（默认0=不限制）。测试时建议 --limit 3 先跑通")
    args = parser.parse_args()
    ingest_all(max_books=args.limit)
