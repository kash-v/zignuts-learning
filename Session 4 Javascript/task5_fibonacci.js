function printFibonacci() {
    let count = Number(document.getElementById("steps").value);
    let first = 0;
    let second = 1;
    let series = [];

    for (let i = 0; i < count; i++) {
        series.push(first);

        let next = first + second;
        first = second;
        second = next;
    }

    document.getElementById("result").innerText = series.join(", ");
}
