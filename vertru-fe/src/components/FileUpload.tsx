import React, { useState, useRef } from "react";
import "./FileUpload.css";

interface FileUploadProps {
  onUploadSuccess?: (data: any) => void;
  onUploadError?: (error: string) => void;
  extractEndpoint?: string;
}

const FileUpload: React.FC<FileUploadProps> = ({
  onUploadSuccess,
  onUploadError,
  extractEndpoint = "/api/v1/extract",
}) => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState<string>("");
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileSelect = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];

    if (file) {
      // Validate file type
      const allowedTypes = ["application/pdf", "text/plain"];
      const allowedExtensions = [".pdf", ".txt"];

      const isValidType =
        allowedTypes.includes(file.type) ||
        allowedExtensions.some((ext) => file.name.toLowerCase().endsWith(ext));

      if (!isValidType) {
        setUploadStatus("Please select a PDF or TXT file only.");
        setSelectedFile(null);
        return;
      }

      setSelectedFile(file);
      setUploadStatus("");
    }
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setUploadStatus("Please select a file first.");
      return;
    }

    setUploading(true);
    setUploadStatus("Uploading...");

    try {
      const formData = new FormData();
      formData.append("file", selectedFile);

      const response = await fetch(extractEndpoint, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(
          `Upload failed: ${response.status} ${response.statusText}`
        );
      }

      const result = await response.json();
      setUploadStatus("File uploaded successfully!");

      if (onUploadSuccess) {
        onUploadSuccess(result);
      }

      // Reset form
      setSelectedFile(null);
      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }
    } catch (error) {
      const errorMessage =
        error instanceof Error ? error.message : "Upload failed";
      setUploadStatus(`Error: ${errorMessage}`);

      if (onUploadError) {
        onUploadError(errorMessage);
      }
    } finally {
      setUploading(false);
    }
  };

  const handleClear = () => {
    setSelectedFile(null);
    setUploadStatus("");
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  return (
    <div className="file-upload-container">
      <div className="file-upload-section">
        <label htmlFor="file-input" className="file-input-label">
          Choose PDF or TXT file
        </label>
        <input
          id="file-input"
          ref={fileInputRef}
          type="file"
          accept=".pdf,.txt,application/pdf,text/plain"
          onChange={handleFileSelect}
          className="file-input"
          disabled={uploading}
        />
      </div>

      {selectedFile && (
        <div className="file-info">
          <div className="file-details">
            <span className="file-name">{selectedFile.name}</span>
            <span className="file-size">
              ({(selectedFile.size / 1024 / 1024).toFixed(2)} MB)
            </span>
          </div>
          <button
            onClick={handleClear}
            className="clear-button"
            disabled={uploading}
          >
            ×
          </button>
        </div>
      )}

      <div className="upload-actions">
        <button
          onClick={handleUpload}
          disabled={!selectedFile || uploading}
          className="upload-button"
        >
          {uploading ? "Processing..." : "Upload & Extract"}
        </button>
      </div>

      {uploadStatus && (
        <div
          className={`upload-status ${
            uploadStatus.includes("Error") ? "error" : "success"
          }`}
        >
          {uploadStatus}
        </div>
      )}
    </div>
  );
};

export default FileUpload;
