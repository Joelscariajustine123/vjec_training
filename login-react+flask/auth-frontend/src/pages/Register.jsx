import { useState } from "react";
import API from "../api";
import { useNavigate,Link } from "react-router-dom";
import "../styles/Home.css";

function Register(){
  const [form,setForm]=useState({name:"",password:""});
  const navigate=useNavigate();

  const handleChange=e=>{
    setForm({...form,[e.target.name]:e.target.value});
  };

  const handleSubmit=async e=>{
    e.preventDefault();
    await API.post("/register",form);
    alert("Registered Successfully");
    navigate("/");
  };

  return(
    <div className="register-container">
      <h2>Register</h2>
      <form onSubmit={handleSubmit}>
        <input name="name" placeholder="Username" onChange={handleChange}/>
        <input name="password" type="password" placeholder="Password" onChange={handleChange}/>
        <button>Register</button>
        
      </form>
      <p>Already have an account? <Link to="/login">Login</Link></p>
    </div>
  );
}

export default Register;