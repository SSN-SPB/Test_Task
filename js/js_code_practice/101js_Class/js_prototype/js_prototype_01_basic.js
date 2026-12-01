class MyClass {
  constructor() {
    this.a = 100;
  }
  get(addedValue) {
    return `${this.a} + ${addedValue}`;
  }
}
// creating prototype b, c
MyClass.prototype.b = 200;
MyClass.prototype.c = 300;
const obj = new MyClass();
console.log(obj);

// view value of prototype b, c
console.log(obj.b); // 200

// view all prototypes of MyClass
console.log(Object.keys(MyClass.prototype)); // [ 'b', 'c' ]

delete obj.b;
console.log(obj.b); // 200

delete MyClass.prototype.b;
console.log(obj.b); // 200
console.log(Object.keys(MyClass.prototype));

// all prototypes can be viewed by
console.log(Object.getOwnPropertyNames(MyClass.prototype)); // [ 'constructor', 'get', 'c' ]
