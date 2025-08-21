# Basic Blind XSS Lab

This is a very very basic blind XSS lab.

- dummy_app: A fake website where users can leave comments and an admin can view them unsafely (for testing XSS payloads).
- notifier: A small server that receives XSS payloads and sends alerts (e.g., via Telegram).
 
  ## Admin Credentials
    
- Password: `admin123`   
- A random session cookie is generated after login.  
- You can see the **comment section** in the Admin Panel after logging in.
