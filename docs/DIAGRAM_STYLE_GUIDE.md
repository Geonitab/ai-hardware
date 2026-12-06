# Diagram Style Guide

## Purpose

This guide documents the standards for creating brand-compliant diagrams for the book. All diagrams must follow the GEON brand guidelines and maintain professional, consistent visual presentation throughout the publication.

## Brand Compliance Overview

All diagrams must adhere to:
- **GEON Brand Guidelines**: Professional, corporate aesthetic without decorative elements
- **Colour Palette**: Use only defined the book's graphite and copper shades
- **Typography**: Inter font family with appropriate sizing
- **Language**: British English spelling and grammar
- **Professionalism**: Clear, descriptive text without emojis or informal language

For detailed brand requirements, see `docs/archive/book-cover/source/BRAND_GUIDELINES.md`.

## Colour Palette

All diagrams use the graphite and copper colour palette defined in `docs/mermaid-geon-theme.json`. Apply CSS classes to diagram elements using the `:::geon-*` syntax:

### Available Colour Classes

| Class | Colour | Hex Code | Usage |
|-------|--------|----------|-------|
| `:::geon-primary` | Graphite (dark) | #2d343b | Primary elements, strategic components |
| `:::geon-accent` | Copper | #b4531a | Secondary elements, supporting components |
| `:::geon-highlight` | Light copper | #bb5a20 | Emphasis elements, callouts |
| `:::geon-muted` | Warm tint | #f4e9dd | Background, deprecated elements |
| `:::geon-pattern` | Pale copper | #f0c9a0 | Pattern elements, tertiary items |
| `:::geon-outline` | White with Border | White + border | Hollow boxes, outline elements |

### Example Usage

```mermaid
graph LR
    A[Strategic Component]:::geon-primary --> B[Supporting Component]:::geon-accent
    B --> C[Highlighted Element]:::geon-highlight
    D[Background Element]:::geon-muted
```

## Typography

- **Font Family**: Inter (with fallbacks: 'Segoe UI', sans-serif)
- **Base Font Size**: 16px
- **Title Font Size**: 20px
- **Font Weight**: 600 (semi-bold) for labels and titles
- **Text Colour**: Near-black graphite (#15191d)

Typography is automatically applied through the theme configuration. Do not override font settings in individual diagrams.

## Diagram Types with Examples

### Flowcharts and Graphs

Use flowcharts for process flows, system architectures, and component relationships.

```mermaid
graph TB
    subgraph "System Architecture"
        A[Frontend Application]:::geon-primary
        B[API Gateway]:::geon-accent
        C[Backend Services]:::geon-accent
        D[Database]:::geon-highlight
    end
    
    A --> B
    B --> C
    C --> D
    
    class A,B,C,D geon-primary
```

### Sequence Diagrams

Use sequence diagrams for interaction flows and temporal processes.

```mermaid
sequenceDiagram
    participant User as User
    participant System as System
    participant DB as Database
    
    User->>System: Request data
    System->>DB: Query
    DB-->>System: Results
    System-->>User: Response
```

**Important**: No emojis in participant names or labels. Use clear, professional text only.

### Mindmaps

Use mindmaps for concept hierarchies and knowledge structures.

```mermaid
mindmap
  root((AI Architecture))
    Principles
      Version Control
      Automation
      Testing
    Tools
      Terraform
      Ansible
      Pulumi
    Practices
      Documentation
      Review
      Governance
```

### Quadrant Charts

Use quadrant charts for analysis and decision matrices.

```mermaid
quadrantChart
    title Tool Selection Matrix
    x-axis Low Complexity --> High Complexity
    y-axis Low Maturity --> High Maturity
    quadrant-1 Strategic Choice
    quadrant-2 Emerging Options
    quadrant-3 Limited Use
    quadrant-4 Mature Alternatives
```

### Class Diagrams

Use class diagrams for data models and object relationships.

```mermaid
classDiagram
    class Architecture {
        +String version
        +validate()
        +deploy()
    }
    
    class Component {
        +String name
        +configure()
    }
    
    Architecture --> Component : contains
```

### Requirement Diagrams

Use requirement diagrams for tracing requirements to implementation.

```mermaid
requirementDiagram
    requirement business_requirement {
        id: 1
        text: "Secure infrastructure"
        risk: high
        verifymethod: test
    }
    
    functionalRequirement implementation {
        id: 1.1
        text: "Encryption enabled"
        risk: high
        verifymethod: test
    }
    
    business_requirement - contains -> implementation
```

## Do's and Don'ts

### DO

✅ Use `:::geon-*` CSS classes for all styled nodes  
✅ Write all text in British English (organisation, optimisation, behaviour)  
✅ Keep titles clear, professional, and descriptive  
✅ Rely on the central theme file (`mermaid-geon-theme.json`)  
✅ Test diagram rendering before committing  
✅ Use rounded corners (defined in theme)  
✅ Apply consistent stroke widths (defined in theme)  
✅ Use subgraphs to group related elements  
✅ Keep diagrams simple and focused on one concept  
✅ Use descriptive labels that explain the purpose  

### DON'T

❌ Use inline theme configurations or style overrides  
❌ Include emojis in titles, labels, or annotations  
❌ Use American English spellings (organization, optimization, behavior, center)  
❌ Override theme colours manually with hex codes  
❌ Create overly complex diagrams (break into multiple instead)  
❌ Use decorative elements that don't add meaning  
❌ Mix different styling approaches in the same diagram  
❌ Forget to add CSS classes to important nodes  
❌ Use informal language or colloquialisms  
❌ Leave diagrams without meaningful titles  

## File Naming Convention

Diagram files should follow this pattern:

```text
diagram_[chapter]_[description].mmd
```

Examples:
- `diagram_04_iac_tools_quadrant.mmd`
- `diagram_12_requirements_testing.mmd`
- `diagram_23_glossary_class.mmd`
- `code_review_sequence.mmd`

## Validation Process

Before committing diagram changes:

### 1. Verify British English Spelling

```bash
# Check for American spellings in diagram files
grep -ri "organizat\|optimiz\|behavior\|center" docs/images/*.mmd
```

**Expected result**: No matches (empty output)

### 2. Verify No Emojis

```bash
# Search for common emojis in diagram files
find docs/images -name "*.mmd" -exec grep -l "🛠\|🏆\|📊\|🔧\|📈\|💡\|🚀\|✅\|❌\|🎯" {} \;
```

**Expected result**: No files found (empty output)

### 3. Test Diagram Rendering

```bash
# Generate PNG files from Mermaid diagrams
PUPPETEER_EXECUTABLE_PATH=$(which google-chrome) mmdc -i docs/images/your_diagram.mmd -o docs/images/your_diagram.png -t docs/mermaid-geon-theme.json
```

**Expected result**: PNG file generated successfully with correct colours and styling

### 4. Validate Complete Book Build

```bash
# Full book build with all diagrams
bookengine build --all-formats
```

**Expected result**: PDF, EPUB, and DOCX generated successfully in `releases/book/`

## Troubleshooting

### Problem: Colours Not Applying

**Symptom**: Nodes appear in default Mermaid colours instead of the book's graphite and copper shades

**Solution**: 
- Check CSS class syntax: `[Label]:::geon-primary` (note the triple colons)
- Verify the class name is exactly one of: `geon-primary`, `geon-accent`, `geon-highlight`, `geon-muted`, `geon-pattern`, `geon-outline`
- Ensure no extra spaces between node definition and class

### Problem: Text Truncated

**Symptom**: Labels are cut off or abbreviated in rendered PNG

**Solution**:
- Reduce label length to 30-40 characters maximum
- Use `<br/>` to break long labels into multiple lines
- Consider using a note or annotation for detailed text

### Problem: Mermaid Rendering Errors

**Symptom**: `mmdc` command fails with syntax errors

**Solution**:
- Validate Mermaid syntax using online editor: https://mermaid.live
- Check for missing spaces around arrows (`-->`, `->>`)
- Ensure proper indentation in subgraphs
- Verify diagram type keyword is correct (`graph`, `sequenceDiagram`, `classDiagram`, etc.)

### Problem: Theme Not Loading

**Symptom**: Diagrams render with default theme instead of GEON theme

**Solution**:
- Ensure `mmdc` command includes `-t docs/mermaid-geon-theme.json` parameter
- Verify theme file exists and is valid JSON
- Check that `PUPPETEER_EXECUTABLE_PATH` environment variable is set

### Problem: Chrome Executable Error

**Symptom**: `mmdc` fails with "Chrome executable not found"

**Solution**:
```bash
# Set Chrome executable path
export PUPPETEER_EXECUTABLE_PATH=$(which google-chrome)

# Or use chromium if chrome not available
export PUPPETEER_EXECUTABLE_PATH=$(which chromium)
```

## Diagram Creation Workflow

1. **Plan**: Sketch the diagram structure and identify key components
2. **Create**: Write Mermaid syntax in `.mmd` file following naming convention
3. **Style**: Apply appropriate `:::geon-*` classes to all important nodes
4. **Validate**: Run validation checks (spelling, emojis, syntax)
5. **Render**: Generate PNG using `mmdc` with GEON theme
6. **Review**: Verify rendered PNG matches brand guidelines
7. **Commit**: Add both `.mmd` source and `.png` output to version control
8. **Test**: Run full book build to ensure diagram appears correctly

## Common Patterns

### Highlighting Critical Paths

Use `:::geon-primary` for critical path elements:

```mermaid
graph LR
    A[Input]:::geon-muted --> B[Critical Process]:::geon-primary
    B --> C[Output]:::geon-muted
    A --> D[Alternative Path]:::geon-accent
    D --> C
```

### Showing Status or State

Use different classes to indicate state:

```mermaid
graph TD
    A[Active Service]:::geon-primary
    B[Deprecated Service]:::geon-muted
    C[New Service]:::geon-highlight
```

### Grouping with Subgraphs

Use subgraphs for logical grouping:

```mermaid
graph TB
    subgraph "Frontend Layer"
        A[Web App]:::geon-accent
        B[Mobile App]:::geon-accent
    end
    
    subgraph "Backend Layer"
        C[API Gateway]:::geon-primary
        D[Services]:::geon-primary
    end
    
    A --> C
    B --> C
    C --> D
```

## Integration with Build Process

Diagrams are automatically converted during the book build process:

1. **Source Files**: `.mmd` files in `docs/images/` directory
2. **Conversion**: GitHub Actions workflow runs `mmdc` to generate PNG files
3. **Inclusion**: Pandoc embeds PNG files in PDF, EPUB, and DOCX outputs
4. **Version Control**: Both `.mmd` and `.png` files are committed

### Manual Diagram Regeneration

To regenerate all diagrams locally:

```bash
# Navigate to images directory
cd docs/images

# Regenerate all diagrams (requires Chrome/Chromium)
for file in *.mmd; do
    PUPPETEER_EXECUTABLE_PATH=$(which google-chrome) \
    mmdc -i "$file" -o "${file%.mmd}.png" -t ../mermaid-geon-theme.json
done

# Verify count matches
ls -1 *.mmd | wc -l
ls -1 *.png | wc -l
```

## Quality Checklist

Before considering a diagram complete, verify:

- [ ] Diagram uses only GEON colour palette (`:::geon-*` classes)
- [ ] All text uses British English spelling
- [ ] No emojis in titles, labels, or annotations
- [ ] Title is clear, professional, and descriptive
- [ ] Diagram complexity is appropriate (not too busy)
- [ ] PNG renders correctly with theme applied
- [ ] File naming follows convention
- [ ] Both `.mmd` and `.png` are committed
- [ ] Diagram appears correctly in book build
- [ ] Visual hierarchy is clear and logical

## References

- **Editorial Standards**: `docs/STYLE_GUIDE.md`
- **Theme Configuration**: `docs/mermaid-geon-theme.json`
- **Brand Guidelines**: `docs/archive/book-cover/source/BRAND_GUIDELINES.md`
- **Mermaid Documentation**: https://mermaid.js.org/
- **Build Process**: `bookengine build`
- **Book Generator**: `generate_book.py`

## Getting Help

If you encounter issues not covered in this guide:

1. Check existing diagrams in `docs/images/` for examples
2. Review the Mermaid documentation for syntax help
3. Test diagrams in the online editor: https://mermaid.live
4. Verify the build process with: `bookengine build --all-formats`
5. Consult the project README for additional troubleshooting

## Version History

- **v1.0** (2025-11-05): Initial diagram style guide creation
  - Documented GEON colour palette and CSS classes
  - Added examples for all diagram types
  - Defined validation process and quality checklist
  - Created troubleshooting section

## Legibility limits

In print the diagrams are tagged 300 ppi and set at their natural size (`bookengine run png_dpi`, `docs/pandoc.yaml`), so the 20 px labels come out at 9.6 pt whatever the shape of the figure. A diagram wider than about 945 logical px or taller than about 1170 px is shrunk to fit the page, and its labels shrink with it.

A figure is scaled to a text column of about 160 mm, so a wide figure is printed in small type. Follow these limits for every new or changed diagram:

- **One message per figure.** If the caption needs "and" twice, split the figure or move detail into the text.
- **At most 10 elements** (nodes and decisions); 12 is the hard limit.
- **Logical width at most 1000 px** after rendering. Prefer a vertical layout (`TB`) or a single row of at most four or five nodes. A chain of more than four nodes goes in `TB`.
- **Short labels:** at most about five words, never sentences. Put detail in the text.
- **At most one level of subgraph**, no edge labels unless essential, and no repeated filler elements.
- **Matrices become tables.** Rows by columns, lookups and lists are Markdown tables, not figures.
- Update the caption and alt text when elements are removed, and move any information that leaves a figure into the text or a table.

## Readability check

A diagram is shown at about 800 px wide, so a picture 2,768 px wide keeps only a third of its text size. The limits below are checked by `bookengine run validate_diagram_readability` (listed under `checks:` in `book.yaml` and run by `.github/workflows/verify-diagram-readability.yml`); a diagram outside them fails the build.

- Flowcharts run top to bottom (`flowchart TB`): at most three boxes side by side, no long left-to-right chain, no diamonds (write a decision as a rounded box ending in a question mark).
- At most 10 boxes (12 is the hard limit).
- Every label at most 7 words and 45 characters, two lines at most; edge labels one or two words. Details (instruments, thresholds, dates, versions) go in the caption under the figure.
- The rendered PNG is at most 1,800 px wide and no wider than 1.8 : 1.
- Open the rendered PNG at 800 px wide and read every label before you commit.
