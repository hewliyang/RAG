# Migration Guide: Upgrading to PyMuPDF4LLM v0.2.7

## ✅ **Merge Complete!**

Your custom ImageFilters feature has been successfully integrated into the latest upstream version (v0.2.7).

## What Changed

### 1. **ImageFilters Feature Preserved** ✨
Your custom image filtering feature is now part of the codebase:
- `ImageFilters` class is exported from the main package
- `image_checks` parameter added to `to_markdown()`
- Works with both images and vector graphics
- Fully compatible with legacy mode

### 2. **Version Jump: 0.0.11 → 0.2.7**
You're now 107 commits ahead with tons of improvements:
- Better table detection
- Header/footer detection  
- OCR support (optional)
- AI-based layout analysis (optional, requires `pymupdf-layout`)
- New output formats: `to_json()`, `to_text()`
- Much more!

### 3. **Directory Structure Restored**
The upstream structure `pymupdf4llm/pymupdf4llm/` is back (not flattened).
This is the official structure and helps with packaging.

### 4. **Filename Sanitization**
The whitespace fix you made (`.replace(" ", "-")`) was **already in upstream**! 
No changes needed - it's at line 490 in `pymupdf_rag.py`.

---

## API Changes at Caller Level

### ✅ **Good News: Your ImageFilters API is Unchanged!**

If you were using the image_checks feature before, your code **should work as-is**.

### Before (Your Fork):
```python
import pymupdf4llm

# Define filter functions
def filter_small_images(img):
    """Reject images smaller than 100x100"""
    bbox = img.get("bbox") or img  # handle both dict and Rect
    if hasattr(bbox, "width"):
        return bbox.width > 100 and bbox.height > 100
    return True

def filter_by_xref(img):
    """Only accept specific image xrefs"""
    return img.get("xref", -1) in [100, 200, 300]

# Use filters
md_text = pymupdf4llm.to_markdown(
    "document.pdf",
    image_checks=[filter_small_images, filter_by_xref]
)
```

### After (Merged Version):
```python
import pymupdf4llm

# Same filter functions work!
def filter_small_images(img):
    """Reject images smaller than 100x100"""
    bbox = img.get("bbox") or img
    if hasattr(bbox, "width"):
        return bbox.width > 100 and bbox.height > 100
    return True

def filter_by_xref(img):
    """Only accept specific image xrefs"""
    return img.get("xref", -1) in [100, 200, 300]

# Exact same API!
md_text = pymupdf4llm.to_markdown(
    "document.pdf",
    image_checks=[filter_small_images, filter_by_xref]
)
```

**No changes needed!** 🎉

---

## New Features You Can Now Use

### 1. **Page Chunks Output**
```python
md_chunks = pymupdf4llm.to_markdown(
    "document.pdf",
    page_chunks=True  # Returns list of dicts with page metadata
)

for chunk in md_chunks:
    print(f"Page {chunk['page']}: {chunk['text'][:100]}...")
```

### 2. **JSON Output**
```python
json_data = pymupdf4llm.to_json(
    "document.pdf",
    pages=[0, 1, 2]
)
# Returns structured JSON representation
```

### 3. **Plain Text Output**
```python
plain_text = pymupdf4llm.to_text(
    "document.pdf",
    table_format="grid"  # How tables appear in text
)
```

### 4. **OCR Support (Requires Tesseract + OpenCV)**
```python
# Install: pip install opencv-python
# Then install Tesseract on your system

md_text = pymupdf4llm.to_markdown(
    "scanned_document.pdf",
    use_ocr=True,  # Automatically OCR pages that need it
    ocr_dpi=400    # OCR resolution
)
```

### 5. **Advanced Layout Analysis (Requires pymupdf-layout)**
```python
# Install: pip install pymupdf-layout

# Then just import it before pymupdf4llm
import pymupdf.layout  # Enables AI-based layout detection
import pymupdf4llm

md_text = pymupdf4llm.to_markdown(
    "complex_document.pdf",
    header=True,   # Detect and include headers
    footer=True    # Detect and include footers
)
```

### 6. **Image Embedding (Base64)**
```python
md_text = pymupdf4llm.to_markdown(
    "document.pdf",
    embed_images=True,  # Images embedded as base64 in markdown
    image_format="png"
)
# No separate image files created!
```

### 7. **Combining ImageFilters with New Features**
```python
def filter_landscape_images(img):
    """Only accept landscape orientation images"""
    bbox = img.get("bbox") or img
    if hasattr(bbox, "width"):
        return bbox.width > bbox.height
    return True

# Use filters with page chunks and embedded images
chunks = pymupdf4llm.to_markdown(
    "document.pdf",
    image_checks=[filter_landscape_images],
    page_chunks=True,
    embed_images=True,
    show_progress=True  # Show progress bar
)
```

---

## Breaking Changes / Deprecations

### ⚠️ Minor Import Path Change
The package structure is now nested again:

**Before (Your Fork):**
```
pymupdf4llm/
├── __init__.py
├── helpers/
│   └── pymupdf_rag.py
└── setup.py
```

**After (Upstream):**
```
pymupdf4llm/
├── pymupdf4llm/
│   ├── __init__.py
│   ├── helpers/
│   │   ├── pymupdf_rag.py
│   │   ├── document_layout.py
│   │   └── ...
│   └── ...
└── setup.py
```

**Impact:** Only matters if you were directly importing from helpers:
```python
# Old (won't work):
from pymupdf4llm.helpers.pymupdf_rag import IdentifyHeaders

# New (works):
from pymupdf4llm import IdentifyHeaders
# or
from pymupdf4llm.pymupdf4llm.helpers.pymupdf_rag import IdentifyHeaders
```

**Best practice:** Always import from the top-level package:
```python
import pymupdf4llm
# Access everything via pymupdf4llm.xxx
```

---

## Updated Dependencies

### Required:
```bash
pip install pymupdf>=1.26.6
pip install tabulate
```

### Optional Enhancements:
```bash
# For OCR support:
pip install opencv-python

# For advanced AI-based layout (recommended!):
pip install pymupdf-layout>=1.26.6

# For progress bars:
pip install tqdm

# Install everything at once:
pip install "pymupdf4llm[ocr,layout]"
```

---

## Installation

### From Your Merged Fork:
```bash
cd /Users/m1a1/Developer/RAG/pymupdf4llm
pip install -e .
```

### Or Push to GitHub and Install:
```bash
git push origin merge-upstream-v0.2.7
pip install git+https://github.com/hewliyang/RAG.git@merge-upstream-v0.2.7#subdirectory=pymupdf4llm
```

---

## Testing Your Code

### Quick Test Script:
```python
import pymupdf4llm

# Test 1: Basic import
print(f"Version: {pymupdf4llm.__version__}")
print(f"ImageFilters available: {hasattr(pymupdf4llm, 'ImageFilters')}")

# Test 2: Use your filters
def test_filter(img):
    bbox = img.get("bbox") or img
    return hasattr(bbox, "width") and bbox.width > 50

try:
    md = pymupdf4llm.to_markdown(
        "test.pdf",
        image_checks=[test_filter],
        pages=[0]
    )
    print("✓ ImageFilters working!")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 3: New features
try:
    chunks = pymupdf4llm.to_markdown(
        "test.pdf",
        page_chunks=True,
        pages=[0]
    )
    print(f"✓ Page chunks working! Got {len(chunks)} chunks")
except Exception as e:
    print(f"✗ Error: {e}")
```

---

## Summary of Changes

| Feature | Old Fork | New Merged |
|---------|----------|------------|
| **Version** | 0.0.11 | 0.2.7 |
| **ImageFilters** | ✅ Yes | ✅ Yes (preserved!) |
| **Filename sanitization** | ✅ Yes | ✅ Yes (already in upstream) |
| **Directory structure** | Flat | Nested (official) |
| **OCR support** | ❌ No | ✅ Yes (optional) |
| **Layout detection** | ❌ No | ✅ Yes (optional) |
| **JSON output** | ❌ No | ✅ Yes |
| **Plain text output** | ❌ No | ✅ Yes |
| **Page chunks** | ❌ No | ✅ Yes |
| **Header/footer detection** | ❌ No | ✅ Yes (with layout) |
| **Table detection** | Basic | Greatly improved |

---

## Need Help?

If you encounter issues:

1. **Check imports**: Use `import pymupdf4llm` (top-level)
2. **Verify version**: `print(pymupdf4llm.__version__)` should show `0.2.7`
3. **Test filters separately**: Make sure your filter functions still work
4. **Check PyMuPDF version**: `pip install --upgrade pymupdf>=1.26.6`

---

## What's Next?

### Optional: Add ImageFilters to Layout Mode

The current implementation works in **legacy mode** only. If you want ImageFilters to also work when `pymupdf-layout` is installed, you'd need to:

1. Modify `helpers/document_layout.py` to accept `image_checks`
2. Add filtering logic in the `parse_document()` function
3. Apply filters when layout boxes are created

Let me know if you want help with this!

---

**🎉 You're all set! Your custom feature is preserved and you have 107 commits of improvements!**
