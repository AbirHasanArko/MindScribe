from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "MindScribe"
    subtitle.text = "A Premium, Dynamic Content Authoring & Discovery Platform\nTechnical Architecture & Features"

    # Introduction Slide
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "What is MindScribe?"
    tf = body_shape.text_frame
    tf.text = "A next-generation platform for digital publishing."
    
    p = tf.add_paragraph()
    p.text = "Moves beyond traditional CRUD frameworks."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Combines a distraction-free authoring environment with interactive discovery feeds."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Delivers a fluid, SPA-like experience via a reactive monolithic architecture."
    p.level = 1

    # Tech Stack Slide
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "State-of-the-Art Technology Stack"
    tf = body_shape.text_frame
    tf.text = "Engineered for maximum velocity and performance:"
    
    p = tf.add_paragraph()
    p.text = "Backend: Laravel 13 (PHP 8.2+) with Eloquent ORM."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Frontend: Vue.js 3 (Composition API) integrated via Inertia.js."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Styling: Tailwind CSS 3 (Glassmorphism & Dark Mode)."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Storage: SQLite in WAL Mode (Write-Ahead Logging) to eliminate lock contention."
    p.level = 1

    # Headless Editor Slide
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "Robust Content Authoring"
    tf = body_shape.text_frame
    tf.text = "Built on the TipTap Headless Engine (ProseMirror based)."
    
    p = tf.add_paragraph()
    p.text = "Strict Block Architecture: Content parsed and validated as structural JSON."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Enhanced Security: Eliminates XSS vulnerabilities inherent in raw HTML injection."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Media Integration: Asynchronous drag-and-drop image uploading directly inside drafts."
    p.level = 1

    # Dynamic Discovery Feed Slide
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "Dynamic Discovery & Real-Time Interaction"
    tf = body_shape.text_frame
    tf.text = "Premium interactive grid layouts for readers."
    
    p = tf.add_paragraph()
    p.text = "Dynamic Photocards: Intelligent gradient fallbacks utilizing title nomenclature."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Eager-Loaded Aggregates: Real-time calculation of comment counts and star ratings."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Performance: Zero N+1 queries, ensuring rapid data retrieval and fluid state mutations."
    p.level = 1

    # Agile Scrum Slide
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "Agile Scrum Methodology"
    tf = body_shape.text_frame
    tf.text = "Driven by rigorous lifecycle management."
    
    p = tf.add_paragraph()
    p.text = "Sprints: 4 distinct iterations focusing on Security, Authoring, Discovery, and Community."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Traceability: All features documented via Jira User Stories (e.g., MS-4)."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Git Workflow: Strict feature-branch methodology utilizing Jira Smart Commits."
    p.level = 1

    # Conclusion Slide
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Thank You"
    subtitle.text = "MindScribe stands as a highly performant, robust, and scalable solution."

    prs.save('MindScribe_Presentation.pptx')

if __name__ == '__main__':
    create_presentation()
