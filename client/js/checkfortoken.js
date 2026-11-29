console.log(localStorage.getItem('token'));
async function checkForToken() {
  const token = localStorage.getItem('token');
  
  const res = await fetch('/check_token_validity', {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
  if(res.status !==200) {
  localStorage.removeItem('token');
  localStorage.clear();
  }
  const data = await res.json();
  return data;
}

checkForToken()