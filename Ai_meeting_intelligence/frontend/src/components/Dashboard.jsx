function Dashboard({ totalMeetings }) {

    return (

        <div
            className="container mt-4"
        >

            <div className="row">

                <div className="col-md-4">

                    <div className="card shadow">

                        <div className="card-body">

                            <h5>Total Meetings</h5>

                            <h2>{totalMeetings}</h2>

                        </div>

                    </div>

                </div>

                <div className="col-md-4">

                    <div className="card shadow">

                        <div className="card-body">

                            <h5>AI Summaries</h5>

                            <h2>{totalMeetings}</h2>

                        </div>

                    </div>

                </div>

                <div className="col-md-4">

                    <div className="card shadow">

                        <div className="card-body">

                            <h5>Transcripts</h5>

                            <h2>{totalMeetings}</h2>

                        </div>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default Dashboard;