import { useState } from "react";
import axios from "axios";
import { toast } from "react-toastify";
import { useNavigate } from "react-router-dom";

function Register() {

    const navigate = useNavigate();

    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");

    const handleRegister = async () => {

        if (!name || !email || !password) {

            toast.warning("Please fill all fields");

            return;
        }

        try {

            const response = await axios.post(
                "http://127.0.0.1:5000/register",
                {
                    name,
                    email,
                    password
                }
            );

            toast.success(response.data.message);

            navigate("/");

        } catch (error) {

            if (error.response) {

                toast.error(error.response.data.message);

            } else {

                toast.error("Registration Failed");

            }

        }

    };

    return (

        <div className="container mt-5">

            <div className="row justify-content-center">

                <div className="col-md-5">

                    <div className="card shadow p-4">

                        <h2 className="text-center mb-4">

                            Register

                        </h2>

                        <input
                            className="form-control mb-3"
                            placeholder="Name"
                            value={name}
                            onChange={(e)=>setName(e.target.value)}
                        />

                        <input
                            className="form-control mb-3"
                            placeholder="Email"
                            value={email}
                            onChange={(e)=>setEmail(e.target.value)}
                        />

                        <input
                            className="form-control mb-3"
                            type="password"
                            placeholder="Password"
                            value={password}
                            onChange={(e)=>setPassword(e.target.value)}
                        />

                        <button
                            className="btn btn-success w-100"
                            onClick={handleRegister}
                        >
                            Register
                        </button>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default Register;