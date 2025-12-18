# PyMuPDF4LLM Fork Merge Analysis

## Current Status

**You are 107 commits behind upstream** (pymupdf/pymupdf4llm)

- Your fork version: **0.0.11** (based on ~v0.0.9)
- Upstream version: **0.2.7**
- Upstream has gone through MAJOR architectural changes

## Your Custom Changes

### 1. **ImageFilters Feature** ⭐ (Main Custom Feature)
- Added `ImageFilters` class in `pymupdf_rag.py`
- Added `image_checks` parameter to `to_markdown()` function
- Allows filtering images/graphics based on custom criteria
- Lines affected: 55-66, 222, 518, 595

### 2. **Directory Structure Flattening**
- Changed from: `pymupdf4llm/pymupdf4llm/` → `pymupdf4llm/`
- Simplified package structure
- Modified `setup.py` accordingly

### 3. **Removed Content**
- Deleted all documentation (`docs/` folder)
- Deleted examples folder
- Deleted tests
- Simplified README

### 4. **Version & Dependencies**
- Simplified `setup.py`
- Using older PyMuPDF version (1.24.2 vs 1.26.6)

## Upstream Changes (v0.0.11 → v0.2.7)

### Major Features Added:
1. **PyMuPDF-Layout Integration** (v0.2.0) - GAME CHANGER
   - AI-based layout detection
   - Greatly improved table detection
   - Header/footer detection
   - List hierarchy support
   - New output formats: JSON, plain text

2. **OCR Support** (v0.2.0+)
   - Automatic OCR detection
   - Tesseract integration
   - OpenCV dependency for OCR
   - Full-page vs text-only OCR

3. **New Helper Modules**
   - `check_ocr.py` - OCR detection logic
   - `document_layout.py` - Layout-based parsing (648 lines!)
   - `progress.py` - Progress bar support
   - `utils.py` - Shared utilities
   - `versions_file.py` - Version management

4. **API Improvements**
   - New `to_json()` method
   - New `to_text()` method
   - `page_chunks` parameter
   - `page_separators` parameter
   - `table_format` parameter
   - `ocr_dpi` parameter
   - `embed_images` parameter
   - Header/footer control

5. **Dependencies**
   - Added: `tabulate` (required)
   - Optional: `opencv-python` (for OCR)
   - Optional: `pymupdf-layout` (for advanced features)
   - Optional: `tqdm` (for progress bars)

### File Size Comparison:
- `pymupdf_rag.py`: 716 lines (yours) vs 1372 lines (upstream)
- Almost doubled in complexity!

## Compatibility Assessment

### ⚠️ COMPATIBILITY ISSUES:

1. **Architectural Conflict**
   - Upstream uses conditional logic: if `pymupdf-layout` is installed, use new approach; else use legacy
   - Your fork modified the "legacy" code path
   - Upstream's legacy code has also evolved significantly

2. **ImageFilters Feature**
   - Your custom feature does NOT exist in upstream
   - Would need to be re-implemented in BOTH code paths:
     - Legacy path (pymupdf_rag.py)
     - Layout path (document_layout.py)

3. **Import Changes**
   - Upstream: `import pymupdf` (new standard)
   - Your fork: `import pymupdf as fitz` or `import fitz` (legacy)

4. **Directory Structure**
   - Upstream maintains nested: `pymupdf4llm/pymupdf4llm/`
   - Your fork flattened to: `pymupdf4llm/`
   - This is a significant structural difference

## Merge Strategy Options

### Option 1: HARD RESET & REAPPLY (Recommended) ⭐
**Pros:**
- Get all upstream improvements
- Clean merge
- Access to new features (OCR, Layout, JSON output)

**Cons:**
- Lose your directory structure simplification
- Need to re-implement ImageFilters

**Steps:**
1. Clone fresh from upstream
2. Re-implement ImageFilters in both:
   - `pymupdf4llm/helpers/pymupdf_rag.py` (legacy path)
   - `pymupdf4llm/helpers/document_layout.py` (layout path)
3. Test thoroughly

### Option 2: MANUAL MERGE (Complex)
**Pros:**
- Keep your directory structure

**Cons:**
- Very complex due to architectural changes
- High risk of bugs
- Ongoing maintenance burden

**Not Recommended** - The upstream changes are too extensive

### Option 3: STAY ON FORK (Not Recommended)
**Pros:**
- No work needed

**Cons:**
- Missing major improvements
- No OCR support
- No Layout features
- Growing divergence from upstream

## Recommended Action Plan

### Step 1: Clone Fresh Upstream
```bash
git clone https://github.com/pymupdf/pymupdf4llm.git pymupdf4llm-upstream
cd pymupdf4llm-upstream
```

### Step 2: Analyze ImageFilters Integration Points

I can help you identify where to add the ImageFilters feature in the new codebase.

#### In Legacy Mode (pymupdf_rag.py):
- Add `ImageFilters` class (lines ~50-65)
- Add `image_checks=[]` parameter to `to_markdown()`
- Add filtering logic where images are processed

#### In Layout Mode (document_layout.py):
- Need to investigate image handling in layout mode
- Add similar filtering mechanism

### Step 3: Testing Strategy
1. Test with simple PDFs
2. Test image filtering in legacy mode
3. Test image filtering in layout mode (if layout is installed)
4. Verify backward compatibility

## Questions to Consider

1. **Do you need the simplified directory structure?**
   - If yes, you'll have to maintain it yourself (more work)
   - If no, accept upstream structure

2. **Do you need the ImageFilters feature?**
   - How critical is it?
   - Can you describe the use case?

3. **Do you want the new features?** (OCR, Layout, JSON output)
   - These are significant improvements
   - Worth the migration effort?

## My Recommendation

**Start fresh from upstream and re-implement ImageFilters.**

The upstream has made too many fundamental changes. The architecture is completely different. Your ImageFilters feature is relatively small and self-contained, so it should be portable.

The benefits you'll get:
- OCR support
- AI-based layout detection
- Better table detection
- JSON/text output formats
- Active maintenance and bug fixes
- 107 commits worth of improvements

Would you like me to:
1. Help you re-implement ImageFilters in the new codebase?
2. Create a compatibility layer?
3. Something else?

Let me know your priorities and I can guide you through the best approach!
