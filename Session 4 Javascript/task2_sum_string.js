function sumNumbers(text) {
    let numbers = text.split(",");
    let sum = 0;

    for (let number of numbers) {
        sum += Number(number.trim());
    }

    return sum;
}

let text = "1.5, 2.3, 3.1, 4, 5.5, 6, 7, 8, 9, 10.9";
console.log("Sum:", sumNumbers(text));
