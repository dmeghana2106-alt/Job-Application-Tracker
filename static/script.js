// Load all job applications
async function loadJobs() {
    const response = await fetch("/jobs");
    const data = await response.json();

    const applications = data.applications;

    // Update dashboard statistics
    document.getElementById("totalJobs").textContent = applications.length;

    document.getElementById("appliedCount").textContent =
        applications.filter(job => job.status === "Applied").length;

    document.getElementById("interviewCount").textContent =
        applications.filter(job => job.status === "Interview").length;

    document.getElementById("selectedCount").textContent =
        applications.filter(job => job.status === "Selected").length;

    // Display applications
    const jobList = document.getElementById("jobList");
    jobList.innerHTML = "";

    applications.forEach(job => {
        const row = document.createElement("tr");

        const values = [
            job.id,
            job.company,
            job.role,
            job.location || "-"
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        // Status
        const statusCell = document.createElement("td");
        statusCell.textContent = job.status;
        row.appendChild(statusCell);

        // Action buttons
        const actionCell = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.style.background = "#dbeafe";
        editButton.style.color = "#1d4ed8";
        editButton.style.marginRight = "6px";

        editButton.addEventListener("click", () => {
            updateJob(job.id, job.status);
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", () => {
            deleteJob(job.id);
        });

        actionCell.appendChild(editButton);
        actionCell.appendChild(deleteButton);
        row.appendChild(actionCell);

        jobList.appendChild(row);
    });
}


// Add a new job application
document.getElementById("jobForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const jobData = {
        company_name: document.getElementById("company").value,
        job_role: document.getElementById("role").value,
        location: document.getElementById("location").value,
        status: document.getElementById("status").value
    };

    const response = await fetch("/add-job", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(jobData)
    });

    if (response.ok) {
        alert("Application added successfully!");
        document.getElementById("jobForm").reset();
        loadJobs();
    } else {
        alert("Unable to add application.");
    }
});


// Update job status
async function updateJob(jobId, currentStatus) {
    const newStatus = prompt(
        "Enter new status: Applied, Interview, Selected or Rejected",
        currentStatus
    );

    if (!newStatus) return;

    const allowedStatuses = ["Applied", "Interview", "Selected", "Rejected"];

    if (!allowedStatuses.includes(newStatus)) {
        alert("Please enter a valid status.");
        return;
    }

    const response = await fetch(`/update-job/${jobId}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ status: newStatus })
    });

    if (response.ok) {
        alert("Application status updated!");
        loadJobs();
    } else {
        alert("Unable to update application.");
    }
}


// Delete job application
async function deleteJob(jobId) {
    if (!confirm("Are you sure you want to delete this application?")) {
        return;
    }

    const response = await fetch(`/delete-job/${jobId}`, {
        method: "DELETE"
    });

    if (response.ok) {
        alert("Application deleted successfully!");
        loadJobs();
    } else {
        alert("Unable to delete application.");
    }
}

// Search and Filter Applications
function filterApplications() {
    const searchValue = document.getElementById("searchInput").value.toLowerCase();

    const selectedStatus = document.getElementById("statusFilter").value;

    const rows = document.querySelectorAll("#jobList tr");

    rows.forEach(row => {
        const company = row.cells[1].textContent.toLowerCase();
        const role = row.cells[2].textContent.toLowerCase();
        const status = row.cells[4].textContent;

        const matchesSearch =
            company.includes(searchValue) ||
            role.includes(searchValue);

        const matchesStatus =
            selectedStatus === "All" ||
            status === selectedStatus;

        row.style.display =
            matchesSearch && matchesStatus ? "" : "none";
    });
}

// Search event
document.getElementById("searchInput").addEventListener("input", filterApplications);

// Filter event
document.getElementById("statusFilter").addEventListener("change", filterApplications);
// Search applications
document.getElementById("searchInput").addEventListener("input", function() {
    const searchValue = this.value.toLowerCase();

    const rows = document.querySelectorAll("#jobList tr");

    rows.forEach(row => {
        const company = row.cells[1].textContent.toLowerCase();
        const role = row.cells[2].textContent.toLowerCase();

        if (company.includes(searchValue) || role.includes(searchValue)) {
            row.style.display = "";
        } else {
            row.style.display = "none";
        }
    });
});
// Load applications when dashboard opens
loadJobs();