import { useState, useEffect, useRef } from 'react';
import { Send, MessageCircle, User, Building2 } from 'lucide-react';
import {
  getMyConversations,
  getNgoConversations,
  getMessagesByAdoption,
  sendMessage
} from '../../services/message';

interface ChatPageProps {
  currentUser: any;
  interests: string[];
  chatWith?: string | null;
}

export function ChatPage({ currentUser, interests, chatWith }: ChatPageProps) {
  const [conversations, setConversations] = useState<any[]>([]);
  const [selectedAdoptionId, setSelectedAdoptionId] = useState<string | null>(null);
  const [conversationMessages, setConversationMessages] = useState<any[]>([]);
  const [newMessage, setNewMessage] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    async function loadConversations() {
      try {
        if (currentUser.role === 'ADOPTER') {
          const data = await getMyConversations();
          setConversations(data);
        }

        if (currentUser.role === 'NGO') {
          const data = await getNgoConversations();
          setConversations(data);
        }
      } catch (error) {
        console.error(error);
      }
    }

    loadConversations();
  }, [currentUser]);

  useEffect(() => {
    if (chatWith) {
      setSelectedAdoptionId(chatWith);
      const activeConv = conversations.find(c => c.adoptionId === chatWith);
      if (activeConv) {
        getMessagesByAdoption(chatWith)
          .then(data => setConversationMessages(data))
          .catch(error => console.error(error));
      }
    }
  }, [chatWith, conversations]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [conversationMessages, selectedAdoptionId]);

  const handleSelectConversation = async (adoptionId: string) => {
    setSelectedAdoptionId(adoptionId);
    try {
      const data = await getMessagesByAdoption(adoptionId);
      setConversationMessages(data);
    } catch (error) {
      console.error(error);
    }
  };

  const handleSendMessage = async () => {
    if (!newMessage.trim()) return;
    if (!selectedAdoptionId) return;

    try {
      await sendMessage(selectedAdoptionId, newMessage);
      const updated = await getMessagesByAdoption(selectedAdoptionId);
      setConversationMessages(updated);
      setNewMessage('');
    } catch (error) {
      console.error(error);
    }
  };

  const currentSelection = conversations.find(c => c.adoptionId === selectedAdoptionId);

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50/50 via-white to-pink-50/50">
      <div className="max-w-6xl mx-auto px-4 py-6 md:py-8">
        <div className="mb-6 md:mb-8">
          <h1 className="text-3xl md:text-4xl mb-2">Mensagens</h1>
          <p className="text-sm md:text-base text-muted-foreground">
            Converse sobre os critérios de adoção
          </p>
        </div>

        <div className="bg-white rounded-2xl shadow-xl overflow-hidden border border-border h-[calc(100vh-250px)] flex flex-col md:flex-row">
          <div className="w-full md:w-80 border-b md:border-b-0 md:border-r border-border bg-secondary/30 max-h-48 md:max-h-full">
            <div className="p-3 md:p-4 border-b border-border bg-white">
              <h2 className="text-sm md:text-base font-medium flex items-center gap-2">
                <MessageCircle className="w-4 h-4 md:w-5 md:h-5" />
                Conversas
              </h2>
            </div>
            <div className="overflow-y-auto h-[calc(100%-57px)] md:h-[calc(100%-65px)]">
              {conversations.map(conversation => (
                <button
                  key={conversation.adoptionId}
                  onClick={() => handleSelectConversation(conversation.adoptionId)}
                  className={`w-full p-2 md:p-4 text-left hover:bg-accent transition-colors border-b border-border flex items-center gap-2 md:gap-3 ${
                    selectedAdoptionId === conversation.adoptionId ? 'bg-accent' : ''
                  }`}
                >
                  <div className={`w-10 h-10 md:w-12 md:h-12 rounded-full flex items-center justify-center text-white flex-shrink-0 ${
                    currentUser.role === 'ADOPTER'
                      ? 'bg-gradient-to-br from-pink-400 to-pink-600'
                      : 'bg-gradient-to-br from-orange-400 to-orange-600'
                  }`}>
                    {currentUser.role === 'ADOPTER' ? (
                      <Building2 className="w-5 h-5 md:w-6 md:h-6" />
                    ) : (
                      <User className="w-5 h-5 md:w-6 md:h-6" />
                    )}
                  </div>
                  <div className="flex-1 min-w-0">
                    {currentUser.role === 'ADOPTER' ? (
                      <>
                        <p className="text-sm md:text-base font-medium truncate">{conversation.ngo?.name}</p>
                        <p className="text-xs md:text-sm text-muted-foreground truncate">
                          Animal: {conversation.animal?.name}
                        </p>
                        <p className="text-xs text-muted-foreground truncate">
                          Status: {conversation.status}
                        </p>
                      </>
                    ) : (
                      <>
                        <p className="text-sm md:text-base font-medium truncate">{conversation.adopter?.name}</p>
                        <p className="text-xs md:text-sm text-muted-foreground truncate">
                          Animal: {conversation.animal?.name}
                        </p>
                        <p className="text-xs text-muted-foreground truncate">
                          Status: {conversation.status}
                        </p>
                      </>
                    )}
                  </div>
                </button>
              ))}
            </div>
          </div>

          <div className="flex-1 flex flex-col">
            {selectedAdoptionId ? (
              <>
                <div className="p-4 border-b border-border bg-white flex items-center gap-3">
                  <div className={`w-10 h-10 rounded-full flex items-center justify-center text-white ${
                    currentUser.role === 'ADOPTER'
                      ? 'bg-gradient-to-br from-pink-400 to-pink-600'
                      : 'bg-gradient-to-br from-orange-400 to-orange-600'
                  }`}>
                    {currentUser.role === 'ADOPTER' ? (
                      <Building2 className="w-5 h-5" />
                    ) : (
                      <User className="w-5 h-5" />
                    )}
                  </div>
                  <div>
                    <h3 className="font-medium">
                      {currentUser.role === 'ADOPTER'
                        ? currentSelection?.ngo?.name
                        : currentSelection?.adopter?.name}
                    </h3>
                    <p className="text-sm text-muted-foreground">Online</p>
                  </div>
                </div>

                <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-gradient-to-br from-orange-50/30 to-pink-50/30">
                  {conversationMessages.length === 0 && (
                    <div className="text-center py-12">
                      <MessageCircle className="w-16 h-16 text-muted-foreground mx-auto mb-4" />
                      <p className="text-muted-foreground">
                        Nenhuma mensagem ainda. Inicie a conversa!
                      </p>
                    </div>
                  )}

                  {conversationMessages.map(msg => (
                    <div
                      key={msg.id}
                      className={`flex ${
                        msg.sender?.id === currentUser.id
                          ? 'justify-end'
                          : 'justify-start'
                      }`}
                    >
                      <div
                        className={`max-w-[70%] rounded-2xl px-4 py-3 ${
                          msg.sender?.id === currentUser.id
                            ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white rounded-br-sm'
                            : 'bg-white border border-border rounded-bl-sm'
                        }`}
                      >
                        <p className="text-sm">{msg.content}</p>

                        <p
                          className={`text-xs mt-1 ${
                            msg.sender?.id === currentUser.id
                              ? 'text-white/70'
                              : 'text-muted-foreground'
                          }`}
                        >
                          {new Date(msg.createdAt).toLocaleTimeString('pt-BR', {
                            hour: '2-digit',
                            minute: '2-digit'
                          })}
                        </p>
                      </div>
                    </div>
                  ))}
                  <div ref={messagesEndRef} />
                </div>

                <div className="p-4 border-t border-border bg-white">
                  <div className="flex gap-2">
                    <input
                      type="text"
                      value={newMessage}
                      onChange={(e) => setNewMessage(e.target.value)}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter') {
                          handleSendMessage();
                        }
                      }}
                      placeholder="Digite sua mensagem..."
                      className="flex-1 px-4 py-3 rounded-lg bg-input-background border border-border focus:outline-none focus:ring-2 focus:ring-orange-500"
                    />
                    <button
                      onClick={handleSendMessage}
                      className="px-6 py-3 rounded-lg bg-gradient-to-r from-orange-500 to-pink-500 text-white hover:shadow-lg transition-all hover:scale-105 flex items-center gap-2"
                    >
                      <Send className="w-5 h-5" />
                    </button>
                  </div>
                </div>
              </>
            ) : (
              <div className="flex-1 flex items-center justify-center bg-gradient-to-br from-orange-50/30 to-pink-50/30">
                <div className="text-center">
                  <MessageCircle className="w-20 h-20 text-muted-foreground mx-auto mb-4" />
                  <h3 className="text-xl mb-2">Selecione uma conversa</h3>
                  <p className="text-muted-foreground">
                    Escolha um chat para começar a conversar
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
