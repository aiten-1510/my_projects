let birthInput = document.getElementById("birthyear");
let button = document.getElementById("calcBtn");
let result = document.getElementById("result");
button.addEventListener("click", function(){
    let birthYear = birthInput.value;
    if (birthYear === ""){
        result.textContent = "Please Enter your birthyear";
        return;
    }
    let age = 2026 - birthYear;
    result.textContent = " Your age is " + age;
});