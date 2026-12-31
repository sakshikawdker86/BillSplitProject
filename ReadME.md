Is poore **Expense & Split Ledger** project mein Python OOP ke saare main concepts practically use hue hain—aur ek design pattern (**Strategy Pattern**) bhi:

### 1. Classes & Objects

Har real-world cheez ko ek class banaya:

* **`Member`** → person ki identity (`id`, `name`)
* **`Expense`** → ek transaction (`paid_by`, `amount`, `participants`, `strategy`)
* **`Ledger`** → saara state (`members`, `expenses`) aur calculations (`balances()`, `settle_up()`)
* Jab aap `Member("m1", "Sakshi")` ya `Expense(...)` banate ho, wo us class ke **objects** hain.

### 2. Encapsulation (Data + Validation saath mein)

Data aur uske rules ko class ke andar hi rakha hai, taaki galat state na bane:

* `Expense.__init__` check karta hai ki `amount > 0` ho aur kam se kam 1 participant ho.
* `ExactSplit` aur `PercentageSplit` apne constructor/calculation mein check karte hain ki total `amount` ya `100%` ke barabar ho.
* `Ledger` apne `members` aur `expenses` ko ek jagah manage karta hai.

### 3. Abstraction (Sirf "kya", "kaise" chhupa kar)

* **`SplitStrategy(ABC)`** aur **`@abstractmethod`**: yeh ek abstract contract hai jo sirf itna batata hai ki `calculate_shares(amount, participants)` hona chahiye—andar math kaise hoga, wo hide rehta hai.
* `Ledger` bhi sirf `expense.shares()` call karta hai, usko nahi pata ki andar division hua hai ya percentage.

### 4. Inheritance

* **`EqualSplit(SplitStrategy)`**, **`ExactSplit(SplitStrategy)`**, aur **`PercentageSplit(SplitStrategy)`** teeno `SplitStrategy` parent class se inherit karti hain—aur uske abstract method ko apna-apna implementation deti hain.

### 5. Polymorphism (Same method name, alag behavior)

`Expense` ke andar ek hi line hai:

```python
return self.strategy.calculate_shares(self.amount, self.participants)

```

Par runtime par:

* `EqualSplit` ho → barabar baantega.
* `ExactSplit` ho → fixed amounts dega.
* `PercentageSplit` ho → percentage se nikalega.

### 6. Composition (*"Has-a"* Relationship)

Inheritance ke bajay objects ko joda gaya hai:

* **`Expense` *has-a* `Member`** (`paid_by` aur `participants`)
* **`Expense` *has-a* `SplitStrategy`** (`self.strategy`)
* **`Ledger` *has-a* list of `Expense` & dict of `Member`**

### Bonus: Strategy Design Pattern

Aapne split logic ko `Expense` mein `if/else` likh kar nahi thoonka—har split rule ki alag class banayi. Isse kal ko koi naya rule (jaise `ItemizedSplit`) add karna ho to purana `Expense` ya `Ledger` touch nahi karna padega (**Open/Closed Principle**).
