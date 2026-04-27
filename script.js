function handleForm(event) {
    event.preventDefault();
    const name = document.getElementById('name').value;
    const role = document.getElementById('role').value;
    const status = document.getElementById('status');
    
    // Updated success message including the Role
    status.innerText = `Success! Test passed for ${name} (${role})`;
    status.style.color = "#00ff88";
    status.style.fontWeight = "bold";
}
