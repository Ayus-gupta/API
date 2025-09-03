# API 🎬
The **Movie API Application** is a simple yet powerful web app built with **Flask, Jinja2, HTML, CSS, and Vue.js**.  
It allows users to search for **trending movies by genre**, view the **Top 10 results with ratings**, and navigate seamlessly with a responsive interface.

---

## 🚀 Features
- Search movies by **genre**
- Display **Top 10 Trending Movies** with ratings  
- Responsive UI (Desktop, Tablet, Mobile)  
- **Privacy Policy** page for transparency  
- Styled with **Vanilla + Cornsilk theme**  
- Background images with overlay for readability  

---

## 💡 Concepts Used

### 1. **API Integration**
- The app communicates with the **TMDb API**.  
- User input (`genre`) is passed to the API, which returns **JSON data** containing movie details.  
- The server processes this data and displays results dynamically using Jinja2 templates.  

### 2. **Flask Backend**
- Flask handles **routing** and **form submission**.  
- User input is received from a form (`POST` request).  
- Flask makes an API call to TMDb and sends results to the template.  

### 3. **Frontend Rendering**
- HTML templates styled with **CSS** (Vanilla + Cornsilk theme).  
- Vue.js can extend dynamic UI behavior.  

### 4. **Responsive Design**
- Mobile-first design using **Flexbox + Media Queries**.  
- Automatically adapts for desktop, tablet, and mobile.  

### 5. **Privacy and Transparency**
- Dedicated **Privacy Policy page** explaining data handling.  
- No personal user data is stored or misused.  

---

## 🔧 Technologies Used
- **Python (Flask)** → Backend logic & API requests  
- **Jinja2** → Template rendering  
- **HTML5, CSS3** → UI structure & styling  
- **Vue.js (optional)** → Reactive features  
- **TMDb API** → Fetch trending movies by genre  

---

## 📌 How It Works
1. User enters a **movie genre** in the search bar.  
2. Flask backend calls the **TMDb API** with the given genre.  
3. TMDb API returns JSON → Top 10 movies with ratings.  
4. Results are displayed dynamically in an HTML page.  
5. The user can return and search for another genre.  

---

## 📊 Example API Usage

### Request
```http
GET https://api.themoviedb.org/3/discover/movie?api_key=YOUR_API_KEY&with_genres=28

