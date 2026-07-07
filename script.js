// ======================================
// Smart Attendance Management System
// script.js
// ======================================

// Welcome Message
window.onload = function () {
    console.log("Smart Attendance Management System Loaded Successfully!");

    const heading = document.querySelector("h2");
    if (heading) {
        heading.innerHTML = "Welcome Back 👋";
    }
};

// ----------------------------
// Login Validation
// ----------------------------
function validateLogin() {

    const email = document.getElementById("email");
    const password = document.getElementById("password");

    if (!email || !password) {
        return true;
    }

    if (email.value.trim() === "") {
        alert("Please Enter Email ID");
        email.focus();
        return false;
    }

    if (password.value.trim() === "") {
        alert("Please Enter Password");
        password.focus();
        return false;
    }

    return true;
}

// ----------------------------
// Attendance Toggle
// ----------------------------
function toggleAttendance(button) {

    if (button.innerHTML === "Present") {

        button.innerHTML = "Absent";
        button.style.backgroundColor = "#dc2626"; // Red
        button.style.color = "white";

    } else {

        button.innerHTML = "Present";
        button.style.backgroundColor = "#16a34a"; // Green
        button.style.color = "white";

    }
}

// ----------------------------
// Confirm Logout
// ----------------------------
function logout() {

    let answer = confirm("Are you sure you want to logout?");

    if (answer) {
        window.location.href = "index.html";
    }

}

// ----------------------------
// Search Student
// ----------------------------
function searchStudent() {

    let input = document.getElementById("search");

    if (!input) return;

    let filter = input.value.toUpperCase();

    let table = document.getElementById("studentTable");

    let tr = table.getElementsByTagName("tr");

    for (let i = 1; i < tr.length; i++) {

        let td = tr[i].getElementsByTagName("td")[1];

        if (td) {

            let text = td.textContent || td.innerText;

            if (text.toUpperCase().indexOf(filter) > -1) {

                tr[i].style.display = "";

            } else {

                tr[i].style.display = "none";

            }

        }

    }

}

// ----------------------------
// Current Date
// ----------------------------
function showDate() {

    let today = new Date();

    let date =
        today.getDate() + "/" +
        (today.getMonth() + 1) + "/" +
        today.getFullYear();

    let obj = document.getElementById("todayDate");

    if (obj) {
        obj.innerHTML = date;
    }

}

showDate();