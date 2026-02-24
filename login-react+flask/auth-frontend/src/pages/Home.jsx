import { useEffect, useState } from "react";
import API from "../api";
import "../styles/Home.css";
import { useNavigate } from "react-router-dom";

function Home(){
  const [user,setUser]=useState("");
  const navigate=useNavigate();

  useEffect(()=>{
    API.get("/home")
    .then(res=>setUser(res.data.message))
    .catch(()=>navigate("/"));
  },[]);

  const logout=async()=>{
    await API.get("/logout");
    navigate("/");
  };
  console.log(user);
  return(
    <div className="home-container">
      <h1>{user}</h1>
      <button onClick={logout}>Logout</button>
    </div>
  );
}

export default Home;