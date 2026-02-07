const roomName = "global";
const socket = new WebSocket(
    'ws://' + window.location.host + '/ws/chat/' + roomName + '/'
);

socket.onmessage = function(e) {
    const data = JSON.parse(e.data);
    const messages = document.getElementById("messages");

    const div = document.createElement("div");
    div.classList.add("message");

    if (data.sender === CURRENT_USER_EMAIL) {
        div.classList.add("sent");
    } else {
        div.classList.add("received");
    }

    div.innerText = data.message;
    messages.appendChild(div);
};

function sendMessage() {
    const input = document.getElementById("messageInput");

    socket.send(JSON.stringify({
        message: input.value,
        receiver: RECEIVER_EMAIL
    }));

    input.value = "";
}
