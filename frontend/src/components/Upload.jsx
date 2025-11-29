import React, { useState } from "react";
import { uploadFile } from "../api";

export default function Upload() {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setMessage("Please select a file first.");
      return;
    }

    try {
      const response = await uploadFile(file);
      setMessage("File uploaded & processed successfully!");
      console.log("Server response:", response);
    } catch (error) {
      console.error("Upload error:", error);
      setMessage("File upload failed!");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Upload Bank Statement</h2>

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        accept=".pdf,.xlsx,.xls"
      />

      <button
        onClick={handleUpload}
        style={{
          display: "block",
          marginTop: "15px",
          padding: "10px 20px",
          background: "#4B6EF5",
          color: "white",
          borderRadius: "6px",
          border: "none",
          cursor: "pointer",
        }}
      >
        Upload
      </button>

      {message && (
        <p style={{ marginTop: "15px", color: "green" }}>{message}</p>
      )}
    </div>
  );
}

