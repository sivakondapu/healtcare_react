import { useState } from "react";
import DatePicker from "react-datepicker";
import "react-datepicker/dist/react-datepicker.css";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkBreaks from "remark-breaks";

export default function Consultation() {
  const [patientName, setPatientName] = useState("");
  const [visitDate, setVisitDate] = useState(new Date());
  const [notes, setNotes] = useState("");

  const [output, setOutput] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setOutput("");
    setLoading(true);

    try {
      const response = await fetch("http://localhost:8000/api", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          patient_name: patientName,
          date_of_visit: visitDate?.toISOString().slice(0, 10),
          notes,
        }),
      });

      const data = await response.text();
      setOutput(data);
    } catch (err) {
      setOutput("Error occurred");
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <div className="header">ONLINE HEALTH CONSULTATION</div>

      <div className="container">
        <h1 className="title">Consultation Notes</h1>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Patient Name</label>
            <input
              value={patientName}
              onChange={(e) => setPatientName(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label>Date</label>
            <DatePicker
              selected={visitDate}
              onChange={(d) => setVisitDate(d)}
              dateFormat="yyyy-MM-dd"
            />
          </div>

          <div className="form-group">
            <label>Notes</label>
            <textarea
              rows={6}
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              required
            />
          </div>

          <button type="submit" disabled={loading}>
            {loading ? "Generating..." : "Generate Summary"}
          </button>
        </form>

        {output && (
          <div className="output">
            <ReactMarkdown remarkPlugins={[remarkGfm, remarkBreaks]}>
              {output}
            </ReactMarkdown>
          </div>
        )}
      </div>
    </>
  );
}
