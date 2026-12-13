use std::collections::HashSet;
#[derive(Debug, Clone, Copy)]
enum Button {
    Append(u64),
    Multiply(u64),
    Divide(u64),
    Replace(u8, u8),
    Octal,
    Backspace,
}

fn main() {
    let buttons = [
        Button::Backspace,
        Button::Append(2),
        Button::Append(9),
        Button::Replace(0, 4),
        Button::Multiply(9),
        Button::Divide(2),
        Button::Octal,
        Button::Multiply(6),
        Button::Replace(1, 9),
    ];

    println!("{:?}", buttons);
    println!("Append: {}", apply_button(12, Button::Append(9)));
    println!("Multiply: {}", apply_button(12, Button::Multiply(6)));
    println!("Divide: {}", apply_button(12, Button::Divide(2)));
    println!("Backspace: {}", apply_button(12, Button::Backspace));
    println!("Replace: {}", apply_button(10121, Button::Replace(1, 9)));
    println!("Octal: {}", apply_button(10, Button::Octal));

    // Starting state
    let mut current = vec![0];

    // Store all distinct numbers
    let mut all_numbers = HashSet::new();
    all_numbers.insert(0);

    for _ in 0..3 {
        let mut next = Vec::new();

        for &value in &current {
            for &button in &buttons {
                let result = apply_button(value, button);

                next.push(result);
                all_numbers.insert(result);
            }
        }

        current = next;
    }

    // Calculate the sum of distinct numbers
    let answer: u64 = all_numbers.iter().sum();

    println!("Distinct numbers: {}", all_numbers.len());
    println!("Day 5 Answer: {}", answer);
}


fn apply_button(value: u64, button: Button) -> u64 {
    match button {
        Button::Append(digit) => {
            if value == 0 {
                digit
            } else {
                value * 10 + digit
            }
        }

        Button::Multiply(number) => value * number,

        Button::Divide(number) => value / number,

        Button::Backspace => value / 10,

        Button::Replace(from, to) => {
            let number = value.to_string();
            let from_char = char::from_digit(from as u32, 10).unwrap();
            let to_char = char::from_digit(to as u32, 10).unwrap();

            number
                .chars()
                .map(|c| if c == from_char { to_char } else { c })
                .collect::<String>()
                .parse::<u64>()
                .unwrap()
        }

        Button::Octal => {
            let octal = format!("{:o}", value);
            octal.parse::<u64>().unwrap()
        }
    }
}
