document.addEventListener("DOMContentLoaded", function () {
    const labels = document.querySelectorAll("form label");

    labels.forEach(label => {
        const parts = label.textContent.split(':');
        if (parts.length > 1 && parts[1].includes('*')) {
            let content = parts[1].replace(/\*/, '<span style="color:red; font-size:0.9rem"> Required</span>');
            label.innerHTML = parts[0] + ":" + content;
        }
    });
});
