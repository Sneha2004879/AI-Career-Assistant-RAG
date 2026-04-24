function sendMsg() {

    let input = document.getElementById("msg");
    let chatBox = document.getElementById("chatBox");

    let text = input.value.trim();
    if (text === "") return;

    // show user message
    chatBox.innerHTML += `<div class="user-msg">${text}</div>`;

    let msg = text.toLowerCase();

    let replies = [];

    // GREETINGS
    if (msg.includes("hi") || msg.includes("hello") || msg.includes("hey")) {
        replies = [
            "Hey 👋 How are you? Ask me anything about your career.",
            "Hello 🚀 I'm here to help you with coding, jobs, and resumes.",
            "Hi 😊 What would you like to learn today?"
        ];
    }

    // FRONTEND
    else if (msg.includes("frontend")) {
        replies = [
            "For Frontend development, start with HTML, CSS, and JavaScript.",
            "Learn React after JavaScript for better job opportunities 🚀",
            "Build projects like portfolio websites and clones."
        ];
    }

    // BACKEND
    else if (msg.includes("backend")) {
        replies = [
            "For Backend, learn Java or Python with databases.",
            "Understand APIs and server-side logic.",
            "Practice projects like login systems or APIs."
        ];
    }

    // PYTHON
    else if (msg.includes("python")) {
        replies = [
            "Python is great for beginners and AI development 🚀",
            "Learn Flask or Django frameworks.",
            "Try automation and small projects first."
        ];
    }

    // RESUME
    else if (msg.includes("resume")) {
        replies = [
            "Keep your resume short and clean.",
            "Highlight your skills and projects clearly.",
            "One-page resume works best for freshers."
        ];
    }

    // JOB
    else if (msg.includes("job")) {
        replies = [
            "Build strong projects to get a good job 🚀",
            "Practice coding and improve your skills daily.",
            "Consistency is the key to success."
        ];
    }

    // DEFAULT
    else {
        replies = [
            "That's interesting 👍 Keep learning and improving.",
            "Focus on building real-world projects 🚀",
            "Ask me about frontend, backend, Python or resume."
        ];
    }

    // random reply
    let reply = replies[Math.floor(Math.random() * replies.length)];

    setTimeout(() => {
        chatBox.innerHTML += `<div class="bot-msg">${reply}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    }, 500);

    input.value = "";
}