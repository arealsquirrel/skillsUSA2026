const login = async (event) => {
    event.preventDefault();

    const username = event.target.elements.username;
    const password = event.target.elements.password;

    const res = await fetch('/api/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({username: username.value, password: password.value})
    });

    const data = await res.json();
    if (data.success)
        window.location.replace('/index.html');
    else
        alert(data.error);
};

const logout = async () => {
    await fetch('/api/logout', {
        method: 'DELETE'
    });

    window.location.replace('/login.html');
};

const getSelf = async () => {
    const res = await fetch('/api/self');
    const data = await res.json();

    if (data.error) {
        window.location.replace('/login.html');
        return;
    }

    return data.user;
};

const getNotes = async () => {
    const res = await fetch('/api/notes');
    const data = await res.json();
    return data.notes;
};
