import { useEffect, useState } from "react";
import axios from "axios";

import Navbar from "../components/Navbar";
import UploadAudio from "../components/UploadAudio";
import Dashboard from "../components/Dashboard";
import MeetingHistory from "../components/MeetingHistory";

function DashboardPage() {

    const [meetings, setMeetings] = useState([]);

    const loadMeetings = async () => {

        try {

            // Get logged-in user
            const user = JSON.parse(localStorage.getItem("user"));

            if (!user) {
                return;
            }

            const response = await axios.get(
                `http://127.0.0.1:5000/meetings/${user.id}`
            );

            setMeetings(response.data);

        } catch (error) {

            console.log(error);

        }

    };

    useEffect(() => {

        loadMeetings();

    }, []);

    return (

        <div className="bg-light min-vh-100">

            <Navbar />

            <div className="container mt-4">

                <UploadAudio
                    onUploadSuccess={loadMeetings}
                />

                <Dashboard
                    totalMeetings={meetings.length}
                />

                <MeetingHistory
                    meetings={meetings}
                    loadMeetings={loadMeetings}
                />

            </div>

        </div>

    );

}

export default DashboardPage;