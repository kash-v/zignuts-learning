class University {
    constructor(name) {
        this.name = name;
        this.departments = [];
    }

    addDepartment(department) {
        this.departments.push(department);
    }

    removeDepartment(department) {
        this.departments = this.departments.filter(item => item !== department);
    }

    displayDepartments() {
        console.log(this.name);
        console.log(this.departments);
    }
}

let university = new University("Darshan University");

university.addDepartment("Computer Science");
university.addDepartment("Mechanical");
university.addDepartment("Civil");

university.displayDepartments();

university.removeDepartment("Mechanical");

console.log("After removing Mechanical:");
university.displayDepartments();
