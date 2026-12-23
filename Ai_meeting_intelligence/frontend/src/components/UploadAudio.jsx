import { useState } from "react";
import axios from "axios";
import { toast } from "react-toastify";

function UploadAudio({ onUploadSuccess }) {

    const [audio, setAudio] = useState(null);
    const [transcript, setTranscript] = useState("");
    const [summary, setSummary] = useState("");
    const [loading, setLoading] = useState(false);

    const handleUpload = async () => {

        if (!audio) {
            toast.warning("Please choose an audio file.");
            return;
        }

        // Get logged-in user
        const user = JSON.parse(localStorage.getItem("user"));

        if (!user) {
            toast.error("Please login first.");
            return;
        }

        const formData = new FormData();

        // Send audio file
        formData.append("audio", audio);

        // Send logged-in user id
        formData.append("user_id", user.id);

        try {

            setLoading(true);

            const response = await axios.post(
                "http://127.0.0.1:5000/upload",
                formData
            );

            setTranscript(response.data.transcript);
            setSummary(response.data.summary);

            if (onUploadSuccess) {
                onUploadSuccess();
            }

            toast.success("Meeting uploaded successfully!");

        } catch (err) {

            console.log(err);

            toast.error("Upload failed.");

        } finally {

            setLoading(false);

        }

    };

    return (

        <div className="container mt-5">

            <h1 className="text-center mb-4">
                AI Meeting Intelligence Platform
            </h1>

            <div className="card shadow p-4">

                <div className="mb-3">

                    <input
                        type="file"
                        accept=".mp3,.wav"
                        className="form-control"
                        onChange={(e) => setAudio(e.target.files[0])}
                    />

                </div>

                <div className="text-center">

                    <button
                        className="btn btn-primary"
                        onClick={handleUpload}
                        disabled={loading}
                    >

                        {
                            loading
                                ? "Processing..."
                                : "Upload Meeting"
                        }

                    </button>

                </div>

            </div>

            <div className="mt-5">

                <h2>Transcript</h2>

                <textarea
                    className="form-control"
                    rows="12"
                    value={transcript}
                    readOnly
                />

            </div>

            <div className="mt-4">

                <h2>Meeting Summary</h2>

                <textarea
                    className="form-control"
                    rows="18"
                    value={summary}
                    readOnly
                />

            </div>

        </div>

    );

}

export default UploadAudio;