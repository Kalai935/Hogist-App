import React, { useState } from "react";
import axios from "axios";

const EmailBulkUploadForm = () => {
  const [formData, setFormData] = useState({
    subject: "",
    body: "",
    file: null, // CSV, Excel, or PDF file
  });
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleFileChange = (e) => {
    setFormData({ ...formData, file: e.target.files[0] });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");

    try {
      const uploadData = new FormData();
      uploadData.append("subject", formData.subject);
      uploadData.append("body", formData.body);
      if (formData.file) {
        uploadData.append("file", formData.file);
      }

      // Update with your backend endpoint
      await axios.post("http://127.0.0.1:9001/send-bulk-email/", uploadData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMessage("✅ Bulk email file uploaded successfully!");
      setFormData({ subject: "", body: "", file: null });
    } catch (err) {
      console.error("Upload failed:", err);
      setMessage("❌ Failed to upload bulk email file.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="email-form space-y-4 p-6 bg-white shadow-md rounded-lg max-w-md mx-auto border border-gray-200"
    >
      <h2 className="text-xl font-semibold mb-4">📤 Bulk Email Upload</h2>

      <input
        type="text"
        name="subject"
        placeholder="Email Subject"
        value={formData.subject}
        onChange={handleChange}
        required
        className="w-full border border-gray-300 rounded-md p-2 focus:ring focus:ring-blue-100"
      />

      <textarea
        name="body"
        placeholder="Write your message here..."
        value={formData.body}
        onChange={handleChange}
        rows="5"
        required
        className="w-full border border-gray-300 rounded-md p-2 focus:ring focus:ring-blue-100"
      ></textarea>

      <input
        type="file"
        name="file"
        accept=".csv, .xlsx, .xls, .pdf"
        onChange={handleFileChange}
        required
        className="w-full border border-gray-300 rounded-md p-2"
      />

      <button
        type="submit"
        disabled={loading}
        className={`w-full py-2 rounded-md text-white font-medium transition ${
          loading ? "bg-gray-400" : "bg-blue-600 hover:bg-blue-700"
        }`}
      >
        {loading ? "Uploading..." : "Send Bulk Emails"}
      </button>

      {message && (
        <p
          className={`mt-3 font-medium text-center ${
            message.includes("✅") ? "text-green-600" : "text-red-600"
          }`}
        >
          {message}
        </p>
      )}
    </form>
  );
};

export default EmailBulkUploadForm;
