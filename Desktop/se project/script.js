var swiper = new Swiper(".home", {
  spaceBetween: 30,
  centeredSlides: true,
  autoplay: {
    delay: 5000,
    disableOnInteraction: false,
  },
  pagination: {
    el: ".swiper-pagination",
    clickable: true,

  },

});
var swiper = new Swiper(".coming-container", {
  spaceBetween: 30,
  centeredSlides: true,
  autoplay: {
    delay: 2500,
    disableOnInteraction: false,
  },
  pagination: {
    el: ".swiper-pagination",
    clickable: true,
  },
  navigation: {
    nextEl: ".swiper-button-next",
    prevEl: ".swiper-button-prev",
  },
});

document.getElementById("searchBtn").addEventListener("click", getRecommendations);
async function getRecommendations() {
  const movie = document.getElementById("movieInput").value;

  const res = await fetch("http://127.0.0.1:5000/recommend", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ movie })
  });

  const data = await res.json();

  if (data.error) {
    alert(data.error);
    return;
  }

  // save results to localStorage so we can show them on another page
  localStorage.setItem("results", JSON.stringify(data.recommendations));

  window.location.href = "results.html";
}
