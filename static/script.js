
const studentForm = document.getElementById("studentForm");
const studentTable = document.getElementById("studentTable");

let editingStudentId = null;

// Load students from Flask API
async function loadStudents() {
    const response = await fetch("/students");
    const students = await response.json();

    studentTable.innerHTML = "";

    if (students.length === 0) {
        studentTable.innerHTML =
            '<tr><td colspan="5">No student records available</td></tr>';
        return;
    }

    students.forEach(student => {
        const row = document.createElement("tr");

        [student.id, student.name, student.email, student.course]
            .forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

        const actions = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.onclick = () => editStudent(student);

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.onclick = () => deleteStudent(student.id);

        actions.appendChild(editButton);
        actions.appendChild(deleteButton);
        row.appendChild(actions);

        studentTable.appendChild(row);
    });
}

// Add or update student
studentForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const student = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        course: document.getElementById("course").value
    };

    const url = editingStudentId
        ? `/students/${editingStudentId}`
        : "/students";

    const method = editingStudentId ? "PUT" : "POST";

    const response = await fetch(url, {
        method: method,
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    });

    if (response.ok) {
        studentForm.reset();
        editingStudentId = null;
        document.getElementById("submitBtn").textContent = "Add Student";
        loadStudents();
    } else {
        alert("Unable to save student.");
    }
});

// Edit student
function editStudent(student) {
    editingStudentId = student.id;

    document.getElementById("name").value = student.name;
    document.getElementById("email").value = student.email;
    document.getElementById("course").value = student.course;

    document.getElementById("submitBtn").textContent = "Update Student";
}

// Delete student
async function deleteStudent(id) {
    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    const response = await fetch(`/students/${id}`, {
        method: "DELETE"
    });

    if (response.ok) {
        loadStudents();
    } else {
        alert("Unable to delete student.");
    }
}

// Load records when page opens
loadStudents();
