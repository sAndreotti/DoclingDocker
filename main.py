import logging
import os
import shutil
import tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from docling.document_converter import DocumentConverter

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Docling Service", description="API for Docling conversion", version="1.0.0")

@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify service is running and reachable.
    """
    return {"status": "ok", "service": "docling-service"}

@app.post("/convert")
async def convert_document(file: UploadFile = File(...)):
    """
    Convert an uploaded document to Markdown using Docling.
    """
    logger.info(f"Received file: {file.filename}")
    
    # Create a temporary file to save the upload
    # We use delete=False to close and reopen it for Docling, then manually remove it.
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        logger.info(f"Processing file at: {tmp_path}")
        converter = DocumentConverter()
        result = converter.convert(tmp_path)
        
        # Extract markdown content
        # Depending on docling version, export to markdown might be:
        # result.document.export_to_markdown() or similar.
        # Based on typical usage:
        markdown_content = result.document.export_to_markdown()
        
        return JSONResponse(content={"markdown": markdown_content})

    except Exception as e:
        logger.error(f"Conversion failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Conversion failed: {str(e)}")
    
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
            logger.info(f"Cleaned up temp file: {tmp_path}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
