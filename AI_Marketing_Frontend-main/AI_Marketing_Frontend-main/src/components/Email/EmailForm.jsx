import React, { useState } from "react";
import axios from "axios";

const EmailForm = () => {
  const [formData, setFormData] = useState({
    to: "",
    subject: "",
    body: "",
  });
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setFormData((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");

    try {
      const formDataObj = new FormData();
      formDataObj.append("to", formData.to);
      formDataObj.append("subject", formData.subject);
      formDataObj.append("body", formData.body);

      await axios.post("http://127.0.0.1:9001/send-email/", formDataObj, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMessage("✅ Email sent successfully!");
      setFormData({ to: "", subject: "", body: "" });
    } catch (err) {
      console.error("Email send failed:", err);
      setMessage("❌ Failed to send email. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="max-w-md mx-auto bg-white shadow-lg rounded-xl p-6 space-y-4 border border-gray-200"
    >
      <h2 className="text-xl font-semibold text-gray-800 mb-2">
        📧 Send an Email
      </h2>

      <input
        type="email"
        name="to"
        placeholder="Recipient Email"
        value={formData.to}
        onChange={handleChange}
        required
        className="w-full border border-gray-300 rounded-md p-2 focus:ring focus:ring-blue-100"
      />

      <input
        type="text"
        name="subject"
        placeholder="Subject"
        value={formData.subject}
        onChange={handleChange}
        required
        className="w-full border border-gray-300 rounded-md p-2 focus:ring focus:ring-blue-100"
      />

      <textarea
        name="body"
        placeholder="Message body..."
        value={formData.body}
        onChange={handleChange}
        rows="5"
        required
        className="w-full border border-gray-300 rounded-md p-2 focus:ring focus:ring-blue-100"
      ></textarea>

      <button
        type="submit"
        disabled={loading}
        className={`w-full py-2 rounded-md text-white font-medium transition ${
          loading ? "bg-gray-400" : "bg-blue-600 hover:bg-blue-700"
        }`}
      >
        {loading ? "Sending..." : "Send Email"}
      </button>

      {message && (
        <p
          className={`text-center font-medium ${
            message.includes("✅") ? "text-green-600" : "text-red-600"
          }`}
        >
          {message}
        </p>
      )}
    </form>
  );
};

export default EmailForm;
