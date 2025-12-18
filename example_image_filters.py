#!/usr/bin/env python3
"""
Example: Using ImageFilters with PyMuPDF4LLM

This demonstrates the custom image filtering feature that allows you to
selectively include/exclude images and vector graphics based on custom criteria.
"""

import pymupdf4llm


def filter_by_size(min_width=100, min_height=100):
    """
    Factory function to create a size filter.
    
    Args:
        min_width: Minimum image width in pixels
        min_height: Minimum image height in pixels
    
    Returns:
        Filter function that rejects images smaller than the threshold
    """
    def size_filter(img):
        # img can be either a dict (for images) or a Rect (for vector graphics)
        bbox = img.get("bbox") if isinstance(img, dict) else img
        
        if hasattr(bbox, "width"):
            return bbox.width >= min_width and bbox.height >= min_height
        return True  # If we can't determine size, accept it
    
    return size_filter


def filter_by_aspect_ratio(min_ratio=0.5, max_ratio=2.0):
    """
    Filter images by aspect ratio (width/height).
    
    Useful for excluding very tall or very wide images.
    """
    def aspect_filter(img):
        bbox = img.get("bbox") if isinstance(img, dict) else img
        
        if hasattr(bbox, "width") and bbox.height > 0:
            ratio = bbox.width / bbox.height
            return min_ratio <= ratio <= max_ratio
        return True
    
    return aspect_filter


def filter_by_xref(allowed_xrefs):
    """
    Filter images by their xref (object reference number).
    
    This is useful when you know specific image xrefs you want to include/exclude.
    """
    def xref_filter(img):
        if isinstance(img, dict):
            xref = img.get("xref", -1)
            return xref in allowed_xrefs
        return True  # Vector graphics don't have xrefs
    
    return xref_filter


def filter_by_position(max_y=500):
    """
    Filter images by vertical position on page.
    
    Example: Only include images in the top half of the page.
    """
    def position_filter(img):
        bbox = img.get("bbox") if isinstance(img, dict) else img
        
        if hasattr(bbox, "y0"):
            return bbox.y0 < max_y
        return True
    
    return position_filter


# Example 1: Basic size filtering
def example_size_filter():
    """Only include images larger than 100x100 pixels"""
    print("Example 1: Size filtering")
    
    md_text = pymupdf4llm.to_markdown(
        "document.pdf",
        image_checks=[filter_by_size(100, 100)],
        write_images=True,
        image_path="output_images"
    )
    
    with open("output_size_filtered.md", "w") as f:
        f.write(md_text)
    print("✓ Saved to output_size_filtered.md")


# Example 2: Multiple filters (AND logic)
def example_multiple_filters():
    """Combine multiple filters - all must pass"""
    print("\nExample 2: Multiple filters")
    
    filters = [
        filter_by_size(50, 50),              # At least 50x50
        filter_by_aspect_ratio(0.5, 2.0),    # Not too tall or wide
        filter_by_position(400),              # Only in top half of page
    ]
    
    md_text = pymupdf4llm.to_markdown(
        "document.pdf",
        image_checks=filters,
        write_images=True
    )
    
    with open("output_multi_filtered.md", "w") as f:
        f.write(md_text)
    print("✓ Saved to output_multi_filtered.md")


# Example 3: Custom filter with complex logic
def example_custom_filter():
    """Create a custom filter with your own logic"""
    print("\nExample 3: Custom filter")
    
    def my_custom_filter(img):
        """
        Example: Only include square-ish images in the middle of the page
        """
        bbox = img.get("bbox") if isinstance(img, dict) else img
        
        if not hasattr(bbox, "width"):
            return True  # Can't determine, accept it
        
        # Check if roughly square (within 20%)
        ratio = bbox.width / bbox.height if bbox.height > 0 else 0
        is_square = 0.8 <= ratio <= 1.2
        
        # Check if in middle third of page (vertically)
        page_height = 792  # standard letter size
        in_middle = page_height/3 <= bbox.y0 <= 2*page_height/3
        
        return is_square and in_middle
    
    md_text = pymupdf4llm.to_markdown(
        "document.pdf",
        image_checks=[my_custom_filter],
        write_images=True
    )
    
    with open("output_custom_filtered.md", "w") as f:
        f.write(md_text)
    print("✓ Saved to output_custom_filtered.md")


# Example 4: Combining with new features
def example_with_new_features():
    """Use ImageFilters with page chunks and embedded images"""
    print("\nExample 4: Filters + new features")
    
    chunks = pymupdf4llm.to_markdown(
        "document.pdf",
        image_checks=[filter_by_size(100, 100)],
        page_chunks=True,        # Get per-page chunks
        embed_images=True,       # Base64 encode images
        show_progress=True       # Show progress bar
    )
    
    print(f"✓ Processed {len(chunks)} pages")
    
    # Process each page separately
    for i, chunk in enumerate(chunks):
        with open(f"output_page_{i}.md", "w") as f:
            f.write(chunk["text"])
    
    print(f"✓ Saved {len(chunks)} page files")


# Example 5: Using ImageFilters class directly
def example_direct_usage():
    """Use ImageFilters class for more control"""
    print("\nExample 5: Direct ImageFilters usage")
    
    # Create an ImageFilters instance
    image_filter = pymupdf4llm.ImageFilters([
        filter_by_size(80, 80),
        filter_by_aspect_ratio(0.3, 3.0)
    ])
    
    # Test on a sample image dict
    sample_image = {
        "bbox": type('Rect', (), {"width": 150, "height": 200})(),
        "xref": 100
    }
    
    result = image_filter.check_img(sample_image)
    print(f"  Sample image passes filters: {result}")
    
    # Use in to_markdown
    md_text = pymupdf4llm.to_markdown(
        "document.pdf",
        image_checks=image_filter.filters  # Pass the filters list
    )
    
    print("✓ Processed with direct ImageFilters")


if __name__ == "__main__":
    print("PyMuPDF4LLM ImageFilters Examples")
    print("=" * 50)
    
    # Check that ImageFilters is available
    if not hasattr(pymupdf4llm, "ImageFilters"):
        print("ERROR: ImageFilters not available!")
        print("Make sure you're using the merged version with ImageFilters support.")
        exit(1)
    
    print(f"PyMuPDF4LLM version: {pymupdf4llm.__version__}")
    print(f"ImageFilters available: ✓")
    print()
    
    # NOTE: Replace "document.pdf" with your actual PDF file path
    print("NOTE: Update 'document.pdf' in the examples with your PDF file path")
    print()
    
    # Uncomment the examples you want to run:
    # example_size_filter()
    # example_multiple_filters()
    # example_custom_filter()
    # example_with_new_features()
    # example_direct_usage()
    
    print("\n" + "=" * 50)
    print("To run examples, uncomment the function calls above")
    print("and update the PDF file path.")
