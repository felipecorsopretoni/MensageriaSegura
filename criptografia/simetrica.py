from typing import Tuple
import os

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class CriptografiaSimetrica:
	"""
	Classe POJO para criptografia simétrica usando AES-GCM.
	Encapsula funcionalidades de cifragem e decifragem usando algoritmo AES-GCM.
	"""
	
	# Constantes da classe
	_SALT_LENGTH = 16
	_KEY_LENGTH = 32
	_NONCE_LENGTH = 12
	_ITERATIONS = 200_000
	
	def __init__(self):
		"""Construtor padrão da classe."""
		pass
	
	def _derive_key(self, password: str, salt: bytes, length: int = None) -> bytes:
		"""
		Deriva uma chave usando PBKDF2-HMAC-SHA256.
		
		Args:
			password: Senha para derivar a chave
			salt: Salt aleatório
			length: Tamanho da chave (usa padrão da classe se None)
			
		Returns:
			Chave derivada em bytes
		"""
		if length is None:
			length = self._KEY_LENGTH
			
		kdf = PBKDF2HMAC(
			algorithm=hashes.SHA256(),
			length=length,
			salt=salt,
			iterations=self._ITERATIONS,
		)
		return kdf.derive(password.encode("utf-8"))
	
	def cifrar(self, mensagem: str, senha: str) -> Tuple[bytes, bytes, bytes]:
		"""
		Cifra uma mensagem usando algoritmo AES-GCM.
		
		Args:
			mensagem: Texto a ser cifrado
			senha: Senha/chave para cifragem
			
		Returns:
			Tupla (salt, nonce, ciphertext)
			- salt: 16 bytes aleatórios
			- nonce: 12 bytes aleatórios (IV para AES-GCM)
			- ciphertext: Texto cifrado
		"""
		salt = os.urandom(self._SALT_LENGTH)
		key = self._derive_key(senha, salt, self._KEY_LENGTH)
		aesgcm = AESGCM(key)
		nonce = os.urandom(self._NONCE_LENGTH)
		ct = aesgcm.encrypt(nonce, mensagem.encode("utf-8"), associated_data=None)
		return salt, nonce, ct
	
	def decifrar(self, salt: bytes, nonce: bytes, ciphertext: bytes, senha: str) -> str:
		"""
		Decifra uma mensagem usando algoritmo AES-GCM.
		
		Args:
			salt: Salt usado na cifragem
			nonce: Nonce usado na cifragem (12 bytes)
			ciphertext: Texto cifrado
			senha: Senha/chave para decifragem
			
		Returns:
			Mensagem decifrada em texto plano
		"""
		key = self._derive_key(senha, salt, self._KEY_LENGTH)
		aesgcm = AESGCM(key)
		pt = aesgcm.decrypt(nonce, ciphertext, associated_data=None)
		return pt.decode("utf-8")


def cifrar(mensagem: str, senha: str, algoritmo: str = "aes-gcm") -> Tuple[bytes, bytes, bytes]:
	"""
	Função de conveniência que delega para a classe CriptografiaSimetrica.
	
	Args:
		mensagem: Texto a ser cifrado
		senha: Senha/chave para cifragem
		algoritmo: Algoritmo a ser usado (apenas "aes-gcm" é suportado)
		
	Returns:
		Tupla (salt, nonce, ciphertext)
	"""
	if algoritmo != "aes-gcm":
		raise ValueError("Apenas algoritmo 'aes-gcm' é suportado")
	crypto = CriptografiaSimetrica()
	return crypto.cifrar(mensagem, senha)


def decifrar(salt: bytes, nonce: bytes, ciphertext: bytes, senha: str, algoritmo: str = "aes-gcm") -> str:
	"""
	Função de conveniência que delega para a classe CriptografiaSimetrica.
	
	Args:
		salt: Salt usado na cifragem
		nonce: Nonce usado na cifragem
		ciphertext: Texto cifrado
		senha: Senha/chave para decifragem
		algoritmo: Algoritmo usado na cifragem (apenas "aes-gcm" é suportado)
		
	Returns:
		Mensagem decifrada em texto plano
	"""
	if algoritmo != "aes-gcm":
		raise ValueError("Apenas algoritmo 'aes-gcm' é suportado")
	crypto = CriptografiaSimetrica()
	return crypto.decifrar(salt, nonce, ciphertext, senha)


