
const urlInput = document.getElementById("urlInput");
const shortenBtn = document.getElementById("shortenBtn");
const result = document.getElementById("result");
const shortenForm = document.getElementById("shortenForm");

shortenForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const originalUrl = urlInput.value.trim();

    if (!originalUrl) {
        result.textContent = "Please enter a URL!";
        return;
    }

    shortenBtn.disabled = true;
    shortenBtn.textContent = "Shortening...";
    result.textContent = "";

    try {
        const response = await fetch("/shorten", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                url: originalUrl
            })
        });

        const data = await response.json();

        if (!response.ok) {
            const message = Array.isArray(data.detail)
                ? data.detail.map(error => error.msg).join(", ")
                : data.detail || "Something went wrong";

            throw new Error(message);
        }

        const linkText = document.createTextNode(
            "Your shortened URL: "
        );

        const link = document.createElement("a");
        link.href = data.short_url;
        link.textContent = data.short_url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";

        const copyBtn = document.createElement("button");
        copyBtn.type = "button";
        copyBtn.textContent = "Copy URL";

        copyBtn.addEventListener("click", async function () {
            try {
                await navigator.clipboard.writeText(data.short_url);
                copyBtn.textContent = "Copied!";
            } catch (error) {
                copyBtn.textContent = "Copy failed";
            }
        });

        result.replaceChildren(
            linkText,
            link,
            document.createElement("br"),
            copyBtn
        );

    } catch (error) {
        result.textContent = "Error: " + error.message;
    }

    finally {
        shortenBtn.disabled = false;
        shortenBtn.textContent = "Shorten URL";
    }

});
