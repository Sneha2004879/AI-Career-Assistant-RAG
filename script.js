function readPDF() {

    let file = document.getElementById("file").files[0];

    if (!file) {
        alert("Please select a PDF file!");
        return;
    }

    let reader = new FileReader();

    reader.onload = function () {

        let typedarray = new Uint8Array(this.result);

        pdfjsLib.getDocument(typedarray).promise.then(function (pdf) {

            let pages = [];

            for (let i = 1; i <= pdf.numPages; i++) {
                pages.push(
                    pdf.getPage(i).then(page => {
                        return page.getTextContent().then(text => {
                            return text.items.map(item => item.str).join(" ");
                        });
                    })
                );
            }

            Promise.all(pages).then(function (texts) {

                let fullText = texts.join(" ").toLowerCase();

                analyzeResume(fullText);

            });

        });

    };

    reader.readAsArrayBuffer(file);
}


// REAL ANALYSIS LOGIC
function analyzeResume(text) {

    let score = 0;
    let strengths = [];
    let weaknesses = [];

    // SKILLS CHECK
    if (text.includes("html")) { score += 15; strengths.push("HTML"); }
    if (text.includes("css")) { score += 15; strengths.push("CSS"); }
    if (text.includes("javascript")) { score += 20; strengths.push("JavaScript"); }
    if (text.includes("react")) { score += 20; strengths.push("React"); }
    if (text.includes("java")) { score += 15; strengths.push("Java"); }
    if (text.includes("python")) { score += 15; strengths.push("Python"); }

    // WEAKNESS CHECK
    if (!text.includes("project")) weaknesses.push("No projects mentioned");
    if (!text.includes("github")) weaknesses.push("No GitHub link");
    if (!text.includes("intern")) weaknesses.push("No internship experience");

    // ROLE DECISION
    let role = "";

    if (score >= 70) {
        role = "Job Ready Developer 🚀";
    } else if (score >= 40) {
        role = "Junior Developer / Intern";
    } else {
        role = "Beginner - Needs Improvement";
    }

    // FINAL RESULT
    let result = `
        📊 SCORE: ${score}%

        🎯 ROLE: ${role}

        ✔ STRENGTHS:
        ${strengths.join(", ") || "Basic knowledge"}

        ❌ WEAKNESSES:
        ${weaknesses.join(", ") || "No major issues"}
    `;

    localStorage.setItem("result", result);

    alert("Resume Analysis Done!");

    window.location.href = "result.html";
}