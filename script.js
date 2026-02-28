
async function send(){
let message = msg.value;
let res = await fetch(
"http://127.0.0.1:8000/chat",
{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({message})
});
let data = await res.json();
chat.innerHTML += "<p><b>You:</b>"+message+"</p>";
chat.innerHTML += "<p><b>Copilot:</b>"+data.response+"</p>";
}

async function upload(){
let file = document.getElementById("file").files[0];
let form = new FormData();
form.append("file",file);
await fetch("http://127.0.0.1:8000/upload",{
method:"POST",
body:form
});
}
