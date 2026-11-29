async function fetchAppointments() {
  try {
    const response = await fetch("/get_patient_appointments", {
      method: "GET",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${localStorage.getItem("token")}`,
      },
    });
    const data = await response.json();
    return data;

  } catch (error) {
    console.error(error);
    return;
  }
}


export { fetchAppointments };