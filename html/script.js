
document.querySelector("form").addEventListener("submit", function(e){          

    let username = document.getElementById("username").value.trim();
    let password = document.getElementById("password").value.trim();
    let confirmPassword = document.getElementById("confirm-password").value.trim();

    // Username validation
    if(username === ""){
        alert("Username is required");
        e.preventDefault();
        return;
    }

    // Password validation
    if(password === ""){
        alert("Password is required");
        e.preventDefault();
        return;
    }

    // Password length
    if(password.length < 6){
        alert("Password must be at least 6 characters");
        e.preventDefault();
        return;
    }

    // Confirm password match
    if(password !== confirmPassword){
        alert("Passwords do not match");
        e.preventDefault();
        return;
    }

    alert("Registration Successful!");
});


document.querySelector("form").addEventListener("submit", function(e){

    let username = document.getElementById("username").value.trim();
    let password = document.getElementById("password").value.trim();

    // Username validation
    if(username === ""){
        alert("Username is required");
        e.preventDefault();
        return;
    }

    // Password validation
    if(password === ""){
        alert("Password is required");
        e.preventDefault();
        return;
    }

    // Password length check
    if(password.length < 6){
        alert("Password must be at least 6 characters");
        e.preventDefault();
        return;
    }

    alert("Login Successful!");
});