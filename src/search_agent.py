"""
검색 에이전트 모듈

SearchAgent는 웹 검색 도구들을 오케스트레이션하는 상위 레벨 클래스입니다.
src/tools/web_search.py의 함수들을 조합하여 사용합니다.
"""

import logging
from typing import Optional, List
from src.tools.web_search import (
    SearchResult,
    tavily_search,
    tavily_search_with_context,
    format_search_result_for_llm,
    optimize_search_query,
)

# 로깅 설정
logger = logging.getLogger(__name__)


class SearchAgent:
    """
    웹 검색 도구들을 오케스트레이션하는 상위 레벨 클래스.
    
    Tavily API를 사용한 웹 검색 기능을 제공하며, 쿼리 최적화,
    검색 히스토리 관리 등의 기능을 포함합니다.
    
    Attributes:
        max_results (int): 기본 검색 결과 개수 (1-10 범위)
        optimize_queries (bool): 검색 쿼리 최적화 여부
        search_history (List[SearchResult]): 검색 히스토리 리스트
        
    Example:
        >>> agent = SearchAgent(max_results=5, optimize_queries=True)
        >>> result = agent.search("AI trends 2024")
        >>> print(f"검색 결과: {result.result_count}개")
    """
    
    def __init__(
        self,
        max_results: int = 5,
        optimize_queries: bool = True
    ):
        """
        SearchAgent 인스턴스를 초기화합니다.
        
        Args:
            max_results: 기본 검색 결과 개수 (1-10 범위, 기본값: 5)
            optimize_queries: 검색 쿼리 최적화 여부 (기본값: True)
            
        Raises:
            ValueError: max_results가 1-10 범위를 벗어난 경우
        """
        # max_results 범위 검증
        if not (1 <= max_results <= 10):
            raise ValueError("max_results는 1과 10 사이의 값이어야 합니다.")
        
        # 속성 초기화
        self.max_results = max_results
        self.optimize_queries = optimize_queries
        self.search_history: List[SearchResult] = []
        
        # 로깅
        logger.info(
            f"SearchAgent 초기화 - max_results: {max_results}, "
            f"optimize_queries: {optimize_queries}"
        )
    
    def search(
        self,
        query: str,
        search_depth: str = "basic",
        include_answer: bool = True,
        max_results: Optional[int] = None,
        optimize_query: Optional[bool] = None
    ) -> SearchResult:
        """
        웹 검색을 수행합니다.
        
        Args:
            query: 검색할 쿼리 문자열
            search_depth: 검색 깊이 ("basic" 또는 "advanced", 기본값: "basic")
            include_answer: AI 요약 답변 포함 여부 (기본값: True)
            max_results: 최대 검색 결과 개수 (None이면 self.max_results 사용)
            optimize_query: 쿼리 최적화 여부 (None이면 self.optimize_queries 사용)
        
        Returns:
            SearchResult: 검색 결과 객체
            
        Raises:
            ValueError: query가 비어있는 경우
            
        Example:
            >>> agent = SearchAgent()
            >>> result = agent.search("Python web framework")
            >>> print(f"검색 결과: {result.result_count}개")
        """
        # 입력 검증
        if not query or not query.strip():
            raise ValueError("검색 쿼리는 비어있을 수 없습니다.")
        
        original_query = query.strip()
        
        # optimize_query 처리
        should_optimize = optimize_query if optimize_query is not None else self.optimize_queries
        
        if should_optimize:
            optimized_query = optimize_search_query(original_query)
            if optimized_query != original_query:
                logger.info(
                    f"쿼리 최적화: '{original_query}' -> '{optimized_query}'"
                )
            query = optimized_query
        else:
            query = original_query
        
        # max_results 처리
        results_count = max_results if max_results is not None else self.max_results
        
        # tavily_search() 호출
        result = tavily_search(
            query=query,
            search_depth=search_depth,
            include_answer=include_answer,
            max_results=results_count,
        )
        
        # 원본 쿼리를 result.query에 저장 (최적화된 쿼리 대신)
        result.query = original_query
        
        # search_history에 추가
        self.search_history.append(result)
        
        # 결과 반환
        return result
    
    def search_with_context(
        self,
        query: str,
        context: str,
        max_results: Optional[int] = None
    ) -> SearchResult:
        """
        컨텍스트를 포함하여 웹 검색을 수행합니다.
        
        Args:
            query: 검색할 쿼리 문자열
            context: 검색에 포함할 컨텍스트 정보
            max_results: 최대 검색 결과 개수 (None이면 self.max_results 사용)
        
        Returns:
            SearchResult: 검색 결과 객체
            
        Raises:
            ValueError: query나 context가 비어있는 경우
            
        Example:
            >>> agent = SearchAgent()
            >>> result = agent.search_with_context(
            ...     query="성능 최적화",
            ...     context="Python 웹 프레임워크"
            ... )
        """
        if not query or not query.strip():
            raise ValueError("검색 쿼리는 비어있을 수 없습니다.")
        
        if not context or not context.strip():
            raise ValueError("컨텍스트는 비어있을 수 없습니다.")
        
        # max_results 처리
        results_count = max_results if max_results is not None else self.max_results
        
        # tavily_search_with_context() 호출
        result = tavily_search_with_context(
            query=query.strip(),
            context=context.strip(),
            max_results=results_count,
        )
        
        # search_history에 추가
        self.search_history.append(result)
        
        # 결과 반환
        return result
    
    def format_for_llm(self, search_result: SearchResult) -> str:
        """
        검색 결과를 LLM 컨텍스트용 마크다운 문자열로 변환합니다.
        
        Args:
            search_result: 포맷팅할 SearchResult 객체
        
        Returns:
            str: 마크다운 형식으로 포맷팅된 검색 결과 문자열
            
        Example:
            >>> agent = SearchAgent()
            >>> result = agent.search("AI trends")
            >>> formatted = agent.format_for_llm(result)
            >>> print(formatted[:200])
        """
        return format_search_result_for_llm(search_result)
    
    def get_sources(self) -> List[str]:
        """
        마지막 검색 결과의 출처 URL 리스트를 반환합니다.
        
        Returns:
            List[str]: 출처 URL 리스트 (검색 히스토리가 비어있으면 빈 리스트)
            
        Example:
            >>> agent = SearchAgent()
            >>> agent.search("Python tutorial")
            >>> sources = agent.get_sources()
            >>> print(f"출처 개수: {len(sources)}")
        """
        if not self.search_history:
            return []
        
        return self.search_history[-1].sources
    
    def get_last_result(self) -> Optional[SearchResult]:
        """
        마지막 검색 결과를 반환합니다.
        
        Returns:
            Optional[SearchResult]: 마지막 검색 결과 (없으면 None)
            
        Example:
            >>> agent = SearchAgent()
            >>> agent.search("AI trends")
            >>> last_result = agent.get_last_result()
            >>> if last_result:
            ...     print(f"결과 수: {last_result.result_count}")
        """
        if not self.search_history:
            return None
        
        return self.search_history[-1]
    
    def get_search_count(self) -> int:
        """
        검색 히스토리의 검색 횟수를 반환합니다.
        
        Returns:
            int: 검색 히스토리 길이
            
        Example:
            >>> agent = SearchAgent()
            >>> agent.search("query1")
            >>> agent.search("query2")
            >>> print(f"검색 횟수: {agent.get_search_count()}")
            2
        """
        return len(self.search_history)
    
    def clear_history(self) -> None:
        """
        검색 히스토리를 초기화합니다.
        
        Example:
            >>> agent = SearchAgent()
            >>> agent.search("query1")
            >>> agent.clear_history()
            >>> print(agent.get_search_count())
            0
        """
        count = len(self.search_history)
        self.search_history.clear()
        logger.info(f"검색 히스토리 초기화 - 삭제된 검색 기록: {count}개")
