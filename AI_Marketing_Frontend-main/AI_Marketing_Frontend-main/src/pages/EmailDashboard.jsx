import React from "react";
import EmailForm from "../components/Email/EmailForm";
import BulkEmailUpload from "../components/Email/BulkEmailUpload";

const EmailDashboard = () => {
  return (
    <div
      style={{
        padding: "2rem",
        backgroundColor: "#f9fafb",
        minHeight: "calc(100vh - 4rem)",
        overflowY: "auto",
      }}
    >
      <h1
        style={{
          fontSize: "1.8rem",
          fontWeight: "700",
          color: "#111827",
          marginBottom: "1.5rem",
        }}
      >
        📧 Email Automation Dashboard
      </h1>

      <p style={{ color: "#374151", marginBottom: "2rem" }}>
        Manage your AI-powered email campaigns here. You can generate, schedule, and track
        emails to your clients directly from this dashboard.
      </p>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))",
          gap: "1.5rem",
        }}
      >
        <div
          style={{
            background: "white",
            borderRadius: "0.75rem",
            boxShadow: "0 2px 6px rgba(0,0,0,0.1)",
            padding: "1.5rem",
          }}
        >
         <EmailForm/>
        </div>

        <div
          style={{
            background: "white",
            borderRadius: "0.75rem",
            boxShadow: "0 2px 6px rgba(0,0,0,0.1)",
            padding: "1.5rem",
          }}
        >

        </div>
      </div>
      <BulkEmailUpload/>
    </div>
  );
};

export default EmailDashboard;
