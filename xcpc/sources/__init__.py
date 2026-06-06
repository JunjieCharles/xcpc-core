from xcpc.sources.archive_source import ArchiveDataSource, ArchiveStandingsGenerator
from xcpc.sources.pdf_source import (
    PDFDataSource,
    PDFStandingsGenerator,
    find_pdf_identifier,
    get_pdf_spec,
)
from xcpc.sources.pta_source import PTADataSource, PTAStandingsGenerator, PtaDataSource
from xcpc.sources.rankland_source import RanklandDataSource, SRKStandingsGenerator
from xcpc.sources.xcpcio_source import ICPCStandingsGenerator, XCPCIODataSource

__all__ = [
    "ArchiveDataSource",
    "ArchiveStandingsGenerator",
    "ICPCStandingsGenerator",
    "PDFDataSource",
    "PDFStandingsGenerator",
    "PTADataSource",
    "PTAStandingsGenerator",
    "PtaDataSource",
    "RanklandDataSource",
    "SRKStandingsGenerator",
    "XCPCIODataSource",
    "find_pdf_identifier",
    "get_pdf_spec",
]
