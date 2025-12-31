document.addEventListener("DOMContentLoaded", function() {
    const addTodoButton = document.getElementById("add-todo-button");
    const newTodoInput = document.getElementById("new-todo-input");
    const todoList = document.getElementById("todo-list");

    function createTodoItem(todoText) {
        const todoItem = document.createElement("li");
        const state = document.createElement("select");
        const deleteButton = document.createElement("button");

        // Create and append select options
        state.innerHTML = `<option value="todo">Todo</option>
                            <option value="in-progress">In Progress</option>
                            <option value="done">Done</option>`;

        state.value = "todo";
        deleteButton.textContent = "Delete";

        todoItem.textContent = todoText + " ";
        todoItem.appendChild(state);
        todoItem.appendChild(deleteButton);

        deleteButton.addEventListener("click", function() {
            todoList.removeChild(todoItem);
        });

        return todoItem;
    }

    addTodoButton.addEventListener("click", function() {
        const todoText = newTodoInput.value.trim();
        if (todoText !== "") {
            const todoItem = createTodoItem(todoText);
            todoList.appendChild(todoItem);
            newTodoInput.value = "";
        }
    });
});
