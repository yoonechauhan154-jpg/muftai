# MuftAI CV Builder

A zero-backend, static resume builder. It provides a live ATS-safe resume preview, local browser saving, multiple versions, optional sections, style controls, keyword matching, and PDF export through the browser print dialog.

## Run locally

No install or build step is required.

1. Open PowerShell in this folder.
2. Start a static server:

   ```powershell
   python -m http.server 8080
   ```

3. Visit [http://localhost:8080](http://localhost:8080) in a browser.

Using a local server is recommended because it matches deployment behaviour. You can also open `index.html` directly for basic editing and previewing.

## Project structure

```text
cv-builder/
├── index.html                 # Application, responsive CSS, and client-side logic
├── resume-tips-hindi.html     # Hindi SEO guide
├── ats-resume-guide.html      # ATS SEO guide
├── sample-resumes.html        # Role-wise sample-resume guide
└── README.md
```

The app has no package manager, server, database, or environment variables.

## Features and privacy

- Resume data and named versions are saved in browser `localStorage` only.
- ATS keyword matching is fully client-side: a pasted job description is compared with the current resume text and missing terms are displayed.
- The Gemini AI Bullet Point Rewriter is a disabled feature-flagged UI stub (`aiBulletRewriter: false`). It makes no API calls and sends no resume content anywhere.
- “Share link” encodes resume data in the URL fragment. Anyone with that link can read its contents, so only share it intentionally.
- “Export PDF” opens the browser print dialog; select **Save as PDF**.

## Deploy to Netlify

1. Create a Git repository and push this folder to GitHub, GitLab, or Bitbucket.
2. In Netlify, select **Add new site → Import an existing project**.
3. Connect the repository and select the repository/folder containing this project.
4. Set the build settings:
   - Build command: leave empty
   - Publish directory: `.` (the folder containing `index.html`)
5. Click **Deploy site**.
6. After deployment, open the generated URL and test resume entry, ATS checking, saved drafts, share links, and PDF export.
7. Optionally add a custom domain in **Domain management**.

For manual deployment, drag this folder into Netlify Drop. Do not upload `localStorage` data; it belongs only to each visitor’s browser.

## Google AdSense placeholder

`index.html` includes a labelled, non-interactive placeholder below the hero. When an approved AdSense unit is ready, replace only the placeholder contents with the provider’s approved snippet. Keep the slot outside the editor controls so it never blocks form fields, keyboard navigation, or PDF export.

## Launch checks

- Test at narrow mobile, tablet, and desktop widths.
- Navigate the steps using Tab/Shift+Tab and Arrow keys.
- Use the visible focus state to verify keyboard navigation.
- Check contrast after any brand-colour changes.
- Confirm that the resume preview remains selectable text, not an image or canvas.
