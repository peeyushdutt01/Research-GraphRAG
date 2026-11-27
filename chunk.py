from pathlib import Path
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.chunking import HybridChunker
from docling.datamodel.base_models import  InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer
import json

# Convert PDF
PAPERS_DIR = Path("papers")
OUTPUT_FILE = Path("chunks.jsonl")
EMBED_MODEL = "BAAI/bge-small-en-v1.5"


SKIP_SECTIONS = {"references", "bibliography", "acknowledgments", "acknowledgements"}

def extract_paper_title(doc, fallback:str)-> str:
    """Extract the paper's main title heading from the parsed DoclingDocument"""
    for item, _level in doc.iterate_items():
        label = str(getattr(item, "label", ""))
        text = 