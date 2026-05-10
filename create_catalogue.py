import json

catalogue_data = [
  {
    "entity_id": "4302",
    "name": "Global Skills Development Report",
    "link": "https://www.shl.com/products/product-catalog/view/global-skills-development-report/",
    "job_levels": ["Director", "Entry-Level", "Executive", "General Population", "Graduate", "Manager", "Mid-Professional", "Front Line Manager", "Supervisor"],
    "description": "This report is designed to be given to individuals who have completed the Global Skills Assessment (GSA). With coverage across the Great 8 Domains, this measure of self-reported behaviors offers a complete overview of their current skills. Participants receive actionable tips on leveraging their top skill strengths and how they might develop their growth skills.",
    "keys": ["Ability & Aptitude", "Assessment Exercises", "Biodata & Situational Judgment", "Competencies", "Development & 360", "Personality & Behavior"]
  },
  {
    "entity_id": "3827",
    "name": ".NET Framework 4.5",
    "link": "https://www.shl.com/products/product-catalog/view/net-framework-4-5/",
    "job_levels": ["Professional Individual Contributor", "Mid-Professional"],
    "description": "The.NET Framework 4.5 test measures knowledge of .NET environment. Designed for experienced users, this test covers the following topics: Application Development, Application Foundation, Data Modeling, Deployment, Diagnostics, Performance, Portability, and Security.",
    "keys": ["Knowledge & Skills"]
  },
  {
    "entity_id": "4094",
    "name": ".NET MVC (New)",
    "link": "https://www.shl.com/products/product-catalog/view/net-mvc-new/",
    "job_levels": ["Mid-Professional", "Professional Individual Contributor"],
    "description": "Multi-choice test that measures the knowledge of Model-View-Controller (MVC) architecture, validation, security, routing, and areas.",
    "keys": ["Knowledge & Skills"]
  },
  {
    "entity_id": "4311",
    "name": "AI Skills",
    "link": "https://www.shl.com/products/product-catalog/view/ai-skills/",
    "job_levels": ["General Population"],
    "description": "The AI Skills assessment measures the skills that help candidates successfully leverage AI in their work.",
    "keys": ["Personality & Behavior"]
  },
  {
    "entity_id": "4034",
    "name": "Core Java (Advanced Level) (New)",
    "link": "https://www.shl.com/products/product-catalog/view/core-java-advanced-level-new/",
    "job_levels": ["Mid-Professional", "Professional Individual Contributor"],
    "description": "Multi-choice test that measures the knowledge of basic Java constructs, OOP concepts, files and exception handling, and advanced Java concepts like generics, collections, threads, strings and concurrency.",
    "keys": ["Knowledge & Skills"]
  },
  {
    "entity_id": "3856",
    "name": "Enterprise Leadership Report 1.0",
    "link": "https://www.shl.com/products/product-catalog/view/enterprise-leadership-report/",
    "job_levels": ["Director", "Executive", "Manager", "Mid-Professional"],
    "description": "Assess and benchmark your leaders against enterprise leadership - the model for leader impact to drive business results in a complex work environment.",
    "keys": ["Personality & Behavior"]
  },
  {
    "entity_id": "3935",
    "name": "Entry Level Customer Service (General) Solution",
    "link": "https://www.shl.com/products/product-catalog/view/entry-level-customer-service-general-solution/",
    "job_levels": ["Entry-Level"],
    "description": "The Precise Fit Entry Level Customer Service Solution (General) is for a wide range of entry-level positions where employees are expected to interact with customers when carrying out critical tasks of the job.",
    "keys": ["Competencies", "Personality & Behavior"]
  },
  {
    "entity_id": "743",
    "name": "Executive Scenarios",
    "link": "https://www.shl.com/products/product-catalog/view/executive-scenarios/",
    "job_levels": ["Director", "Executive", "Manager"],
    "description": "Executive Scenarios is a unique test of Managerial Judgement - an individual's ability to decide on effective ways of handling real life situations. It is specifically designed to assess judgement in Executives.",
    "keys": ["Biodata & Situational Judgment"]
  },
  {
    "entity_id": "4078",
    "name": "GIT (New)",
    "link": "https://www.shl.com/products/product-catalog/view/git-new/",
    "job_levels": ["Mid-Professional", "Professional Individual Contributor"],
    "description": "Multi-choice test that measures the knowledge of how to use GIT for version control.",
    "keys": ["Knowledge & Skills"]
  }
]

with open(r'c:\Users\Sonu Raj\Desktop\Task prject2\catalogue.json', 'w', encoding='utf-8') as f:
    json.dump(catalogue_data, f, indent=2)

print("Created catalogue.json")
