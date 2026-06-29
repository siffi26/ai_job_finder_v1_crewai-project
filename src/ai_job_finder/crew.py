import os


from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool,
	ExaSearchTool
)






@CrewBase
class AiJobFinderCrew:
    """AiJobFinder crew"""

    
    @agent
    def resume_analyst(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["resume_analyst"],
            
            
            tools=[				FileReadTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def job_search_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["job_search_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def job_match_reporter(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["job_match_reporter"],
            
            
            tools=[],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def analyze_resume(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_resume"],
            markdown=False,
            
            
        )
    
    @task
    def search_matching_jobs(self) -> Task:
        return Task(
            config=self.tasks_config["search_matching_jobs"],
            markdown=False,
            
            
        )
    
    @task
    def generate_job_match_report(self) -> Task:
        return Task(
            config=self.tasks_config["generate_job_match_report"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the AiJobFinder crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


