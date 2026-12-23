import jsPDF from "jspdf";
import axios from "axios";
import { toast } from "react-toastify";

function MeetingHistory({ meetings, loadMeetings }) {

    // Delete Meeting
    const deleteMeeting = async (id) => {

        const confirmDelete = window.confirm(
            "Are you sure you want to delete this meeting?"
        );

        if (!confirmDelete) return;

        try {

            await axios.delete(
                `http://127.0.0.1:5000/delete/${id}`
            );

            toast.success("Meeting deleted successfully!");

            // Refresh Meeting List
            loadMeetings();

        } catch (error) {

            console.log(error);

            toast.error("Failed to delete meeting.");

        }

    };

    // Download Transcript
    const downloadTranscript = (meeting) => {

        const blob = new Blob(
            [meeting.transcript],
            {
                type: "text/plain"
            }
        );

        const url = window.URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;

        link.download = `${meeting.filename}_Transcript.txt`;

        document.body.appendChild(link);

        link.click();

        document.body.removeChild(link);

        window.URL.revokeObjectURL(url);

    };

    // Export Summary to PDF
    const downloadPDF = (meeting) => {

        const doc = new jsPDF();

        doc.setFontSize(18);
        doc.text("AI Meeting Summary", 20, 20);

        doc.setFontSize(12);

        doc.text(`Meeting : ${meeting.filename}`, 20, 40);
        doc.text(`Date : ${meeting.created_at}`, 20, 50);

        doc.text("Summary :", 20, 70);

        const summary = meeting.summary || "No summary available.";

        const lines = doc.splitTextToSize(summary, 170);

        doc.text(lines, 20, 80);

        doc.save(`${meeting.filename}.pdf`);

    };

    return (

        <div className="container mt-5">

            <h2 className="text-center mb-4">
                📚 Meeting History
            </h2>

            {
                meetings.length === 0 ? (

                    <div className="alert alert-info text-center">

                        <h4>No Meetings Found</h4>

                        <p>Upload your first meeting to see it here.</p>

                    </div>

                ) : (

                    meetings.map((meeting) => (

                        <div
                            key={meeting.id}
                            className="card shadow-lg mb-4"
                        >

                            <div className="card-body">

                                <h4 className="card-title">
                                    🎤 {meeting.filename}
                                </h4>

                                <p className="text-muted">
                                    <strong>Date:</strong> {meeting.created_at}
                                </p>

                                <hr />

                                <h5>📝 Transcript</h5>

                                <textarea
                                    className="form-control"
                                    rows="8"
                                    value={meeting.transcript}
                                    readOnly
                                />

                                <br />

                                <h5>🤖 AI Summary</h5>

                                <textarea
                                    className="form-control"
                                    rows="8"
                                    value={meeting.summary}
                                    readOnly
                                />

                                <br />

                                <h5>🎵 Audio Playback</h5>

                                <audio
                                    controls
                                    className="w-100"
                                >

                                    <source
                                        src={`http://127.0.0.1:5000/uploads/${meeting.filename}`}
                                    />

                                    Your browser does not support audio playback.

                                </audio>

                                <div className="d-flex flex-wrap gap-2 mt-4">

                                    <button
                                        className="btn btn-success"
                                        onClick={() =>
                                            downloadTranscript(meeting)
                                        }
                                    >
                                        📥 Download Transcript
                                    </button>

                                    <button
                                        className="btn btn-warning"
                                        onClick={() =>
                                            downloadPDF(meeting)
                                        }
                                    >
                                        📄 Export PDF
                                    </button>

                                    <button
                                        className="btn btn-danger"
                                        onClick={() =>
                                            deleteMeeting(meeting.id)
                                        }
                                    >
                                        🗑 Delete Meeting
                                    </button>

                                </div>

                            </div>

                        </div>

                    ))

                )
            }

        </div>

    );

}

export default MeetingHistory;