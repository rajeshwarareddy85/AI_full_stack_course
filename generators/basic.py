def service_chai():
    yield  "Masala chai"
    yield  "genger chai"
    yield  "black coffee"

chai=service_chai()
print(next(chai))
print(next(chai))
print(next(chai))