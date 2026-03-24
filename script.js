function doSomething(someFunction) {
    console.log('First');
    someFunction();
    console.log('Second');
};

doSomething(function() {
    console.log('Hello');
}, 
function() {
    console.log('bye');
});
